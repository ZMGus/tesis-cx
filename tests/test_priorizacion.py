"""Pruebas sintéticas de priorización: jerarquía, multietiqueta, Wilson, soporte, Pareto (empates) y recurrencia."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cx_tesis.priorizacion import (SUFIJO_RESIDUAL, asignar_estrato, asignar_periodo, domina, frentes_pareto,  # noqa: E402
                                   indicadores, n_minimo_wilson, ordenar_por_frente, pares_por_nivel, priorizar,
                                   recurrencia, unidades_por_nivel, verificar_jerarquia, wilson)

TAX = {"cat_a": {"codigo": "C01", "padre": None}, "sub_a_x": {"codigo": "C01.1", "padre": "cat_a"},
       "sub_a_y": {"codigo": "C01.2", "padre": "cat_a"}, "cat_b": {"codigo": "C02", "padre": None}}
LARGO = pd.DataFrame([  # r1: padre + 2 hijas; r2: padre sin hija + cat_b; r3: solo cat_b; r4: sin aspectos
    ("r1", "cat_a", "negativa"), ("r1", "sub_a_x", "negativa"), ("r1", "sub_a_y", "positiva"),
    ("r2", "cat_a", "positiva"), ("r2", "cat_b", "neutra"), ("r3", "cat_b", "negativa")],
    columns=["ResponseID", "etiqueta", "polaridad_pred"])
COB = asignar_estrato(pd.DataFrame({"ResponseID": ["r1", "r2", "r3", "r4"], "BaseOrigen": ["Nueva"] * 4,
                                    "OrigenComentario": ["QID4", "QID4", "QID4", "QID40"]}))


class TestJerarquia(unittest.TestCase):
    def test_unidades(self):
        u = unidades_por_nivel(TAX)
        self.assertEqual(u[1], ["cat_a", "cat_b"])
        self.assertEqual(u[2], ["sub_a_x", "sub_a_y", "cat_a" + SUFIJO_RESIDUAL, "cat_b"])

    def test_niveles_sin_doble_conteo(self):
        n1, n2 = pares_por_nivel(LARGO, TAX, 1), pares_por_nivel(LARGO, TAX, 2)
        self.assertEqual(len(n1), 4)                                      # un par por padre activo
        self.assertFalse(n2.duplicated(["ResponseID", "unidad"]).any())
        res = n2[n2["unidad"] == "cat_a" + SUFIJO_RESIDUAL]
        self.assertEqual(res["ResponseID"].tolist(), ["r2"])              # r1 tiene hijas: no entra al residual
        self.assertEqual(res["polaridad_pred"].tolist(), ["positiva"])    # polaridad del par del padre
        self.assertEqual(sorted(n2.loc[n2["ResponseID"] == "r1", "unidad"]), ["sub_a_x", "sub_a_y"])  # multietiqueta

    def test_errores(self):
        with self.assertRaises(ValueError):
            pares_por_nivel(LARGO.assign(polaridad_pred=[None, *LARGO["polaridad_pred"][1:]]), TAX, 1)
        with self.assertRaises(ValueError):
            pares_por_nivel(pd.concat([LARGO, LARGO.iloc[:1]]), TAX, 1)
        with self.assertRaises(ValueError):
            verificar_jerarquia(LARGO[LARGO["etiqueta"] != "cat_a"], TAX)
        verificar_jerarquia(LARGO, TAX)
        with self.assertRaises(ValueError):
            asignar_estrato(pd.DataFrame({"ResponseID": ["x"], "BaseOrigen": ["Nueva"], "OrigenComentario": ["Q9"]}))


class TestWilson(unittest.TestCase):
    def test_valores(self):
        li, ls = wilson(np.array([0, 5, 10]), np.array([10, 10, 10]))
        self.assertAlmostEqual(li[0], 0.0, places=12)
        self.assertAlmostEqual(ls[1] - 0.5, 0.5 - li[1], places=12)       # simétrico en p̂ = 0,5
        self.assertAlmostEqual(ls[2], 1.0, places=12)
        self.assertAlmostEqual(li[1], 0.2366, places=4)                   # valor de referencia (5/10)
        self.assertTrue(np.isnan(wilson(0, 0)[0]))

    def test_n_minimo(self):
        n = n_minimo_wilson(0.10)
        li, ls = wilson(n / 2, n)
        self.assertLessEqual((ls - li) / 2, 0.10)
        li, ls = wilson((n - 1) / 2, n - 1)
        self.assertGreater((ls - li) / 2, 0.10)


class TestIndicadores(unittest.TestCase):
    def test_denominadores_y_ausentes(self):
        t = indicadores(pares_por_nivel(LARGO, TAX, 1), COB, ["cat_a", "cat_b"], "negativa", n_min=2)
        mej = t[t["intencion"] == "mejora"].set_index("unidad")
        self.assertEqual(mej.loc["cat_a", "n_estrato"], 3)
        self.assertEqual(mej.loc["cat_a", "n_aspecto"], 2)
        self.assertAlmostEqual(mej.loc["cat_b", "concentracion"], 0.5)
        self.assertAlmostEqual(mej.loc["cat_b", "concentracion_sin_neutra"], 1.0)   # sin la neutra de r2
        des = t[t["intencion"] == "destacados"].set_index("unidad")            # estrato con un comentario sin aspectos
        self.assertEqual(des.loc["cat_a", "n_aspecto"], 0)
        self.assertTrue(np.isnan(des.loc["cat_a", "concentracion"]))
        self.assertFalse(des["soporte_suficiente"].any())
        pos = indicadores(pares_por_nivel(LARGO, TAX, 1), COB, ["cat_a", "cat_b"], "positiva")
        self.assertEqual(int(pos.loc[(pos["intencion"] == "mejora") & (pos["unidad"] == "cat_b"), "n_objetivo"].iloc[0]), 0)
        with self.assertRaises(ValueError):
            indicadores(pares_por_nivel(LARGO, TAX, 1), COB, ["cat_a"], "mixta")


class TestPareto(unittest.TestCase):
    def test_dominancia(self):
        self.assertTrue(domina([2, 1], [1, 1]))
        self.assertFalse(domina([1, 1], [1, 1]))                           # idénticos: nadie domina
        self.assertFalse(domina([2, 0], [1, 1]))                           # incomparables

    def test_frentes_empates_y_elegibles(self):
        t = pd.DataFrame({"unidad": list("abcdef"), "n_objetivo": [10, 10, 5, 20, 1, 50],
                          "concentracion": [0.5, 0.5, 0.9, 0.2, 0.1, 0.99]})
        fr, nd = frentes_pareto(t, elegibles=[True] * 5 + [False])
        self.assertEqual(fr.tolist()[:5], [1, 1, 1, 1, 2])                 # a = b empatan en el frente 1
        self.assertTrue(np.isnan(fr.iloc[5]) and np.isnan(nd.iloc[5]))     # f no elegible (sin soporte)
        self.assertEqual(nd.tolist()[:5], [1, 1, 1, 1, 0])
        o = ordenar_por_frente(t.assign(frente=fr, n_dominados=nd), list("fedcba"))
        self.assertEqual(o["unidad"].tolist(), list("dcbaef"))            # empates por orden taxonómico dado

    def test_incomparables_en_frentes_distintos(self):
        # a y b son incomparables entre sí, pero c domina a b (no a a): a y c en el frente 1, b en el 2
        t = pd.DataFrame({"n_objetivo": [10, 5, 6], "concentracion": [0.5, 0.9, 0.95]})
        self.assertFalse(domina(t.iloc[0], t.iloc[1]) or domina(t.iloc[1], t.iloc[0]))
        fr, nd = frentes_pareto(t)
        self.assertEqual(fr.tolist(), [1, 2, 1])
        self.assertEqual(nd.tolist(), [0, 0, 1])

    def test_principal_y_exploratorio(self):
        t = indicadores(pares_por_nivel(LARGO, TAX, 2), COB, unidades_por_nivel(TAX)[2], "negativa", n_min=2,
                        n_min_sensibilidad=1)
        self.assertEqual(len(t), 2 * 4)                                     # todas las unidades en ambos estratos
        p = priorizar(t, orden_unidades=unidades_por_nivel(TAX)[2]).set_index(["intencion", "unidad"])
        # principal: solo cat_b (n = 2) es elegible y forma el frente 1; sub_a_x (n = 1) queda fuera
        self.assertEqual(p.loc[("mejora", "cat_b"), "frente"], 1)
        self.assertEqual(int(p["frente"].notna().sum()), 1)
        # exploratorio: sub_a_x (1; 1,0) domina a cat_b (1; 0,5)
        self.assertEqual(p.loc[("mejora", "cat_b"), "frente_exploratorio"], 2)
        self.assertEqual(p.loc[("mejora", "sub_a_x"), "frente_exploratorio"], 1)
        s = priorizar(t, soporte="soporte_sensibilidad").set_index(["intencion", "unidad"])
        self.assertEqual(s.loc[("mejora", "sub_a_x"), "frente"], 1)

    def test_priorizar_por_estrato(self):
        t = indicadores(pares_por_nivel(LARGO, TAX, 2), COB, unidades_por_nivel(TAX)[2], "negativa", n_min=1)
        p = priorizar(t, orden_unidades=unidades_por_nivel(TAX)[2])
        mej = p[p["intencion"] == "mejora"]
        self.assertEqual(mej.loc[mej["frente"] == 1, "unidad"].tolist(), ["sub_a_x"])  # domina a cat_b (1; 0,5)
        self.assertTrue(p.loc[p["intencion"] == "destacados", "frente"].isna().all())


class TestRecurrencia(unittest.TestCase):
    def test_periodos_y_persistencia(self):
        meta = pd.DataFrame({"ResponseID": ["r1", "r2", "r3", "r4"],
                             "RecordedDate": ["2025-04-02 10:00:00.5", "2025-07-15 09:00:00", "2025-09-30 18:00:00.1",
                                              "2025-10-03 08:00:00"]})
        c = asignar_periodo(COB, meta)
        self.assertEqual(c["periodo"].tolist(), ["2025Q2", "2025Q3", "2025Q3", "2025Q4"])
        self.assertEqual(c["periodo_completo"].tolist(), [True, True, True, False])   # Q4 no está cubierto
        tab = pd.DataFrame({"encuesta": "Nueva", "intencion": "mejora", "unidad": ["u"] * 3 + ["v"] * 3,
                            "periodo": ["2025Q2", "2025Q3", "2025Q4"] * 2, "soporte_suficiente": [True] * 5 + [False],
                            "n_aspecto": [5] * 6, "frente": [1, 2, 1, 1, 1, np.nan],
                            "concentracion": [0.2, 0.4, 0.6, 0.5, 0.5, 0.9]})
        r = recurrencia(tab).set_index("unidad")
        self.assertEqual(r.loc["u", "n_periodos_frente1"], 2)
        self.assertAlmostEqual(r.loc["u", "persistencia"], 2 / 3)
        self.assertAlmostEqual(r.loc["u", "pendiente_concentracion"], 0.2)
        self.assertEqual(r.loc["v", "n_periodos"], 2)                      # el período sin soporte se excluye
        self.assertAlmostEqual(r.loc["v", "pendiente_concentracion"], 0.0)


if __name__ == "__main__":
    unittest.main()
