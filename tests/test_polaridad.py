"""Pruebas sintéticas de cx_tesis.polaridad y del guardado reproducible de fichas."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cx_tesis.polaridad import (bootstrap_agrupado, cargar_pares_desarrollo,  # noqa: E402
                                descripciones_aspecto, metricas_polaridad, pesos_clase)
from cx_tesis.registro_experimentos import guardar_ficha_reproducible, nueva_ficha  # noqa: E402


class TestPolaridad(unittest.TestCase):
    def test_pesos_clase(self):
        w = pesos_clase([0] * 100 + [1] * 4 + [2] * 400)
        np.testing.assert_allclose(w, [2.0, 5.0, 1.0])   # sqrt(4)=2; sqrt(100)=10→5; 1
        with self.assertRaises(ValueError):
            pesos_clase([0, 2])

    def test_metricas(self):
        m = metricas_polaridad([0, 1, 2, 2], [0, 2, 2, 2])
        self.assertEqual(m["por_clase"]["neutra"]["f1"], 0.0)
        self.assertEqual(m["matriz_confusion"]["valores"], [[1, 0, 0], [0, 0, 1], [0, 0, 2]])
        self.assertEqual(m["distribucion_predicciones"], {"negativa": 1, "neutra": 0, "positiva": 3})
        self.assertAlmostEqual(m["macro_f1"], round((1 + 0 + 0.8) / 3, 4))

    def test_descripciones(self):
        t = {"cat_a": {"nombre": "A", "padre": None}, "sub_a_b": {"nombre": "B", "padre": "cat_a"}}
        self.assertEqual(descripciones_aspecto(t), {"cat_a": "A", "sub_a_b": "A > B"})

    def test_bootstrap_identidad_y_grupos(self):
        # Cada grupo contiene las tres clases: una predicción perfecta da Macro-F1 = 1 en toda réplica.
        y = np.array([0, 1, 2, 0, 1, 2])
        b = bootstrap_agrupado(y, {"m": y.copy(), "malo": np.zeros(6, int)}, grupos=[0, 0, 0, 1, 1, 1], replicas=20, semilla=1)
        self.assertTrue(np.allclose(b["m"]["macro_f1"], 1.0))
        self.assertTrue(np.allclose(b["malo"]["f1_neutra"], 0.0))

    def test_carga_descarta_test_y_verifica_hash(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            csv = d / "p.csv"
            csv.write_text("particion;clase_id;grupo_id_e2\ntrain;0;1\nval;1;2\ntest;2;3\n", encoding="utf-8")
            man = d / "m.json"
            man.write_text(json.dumps({"procedencia": {"sha256_pares": hashlib.sha256(csv.read_bytes()).hexdigest(),
                                                       "archivo_fuente": "x", "sha256_fuente": "y"},
                                       "codificacion_clases": {"negativa": 0, "neutra": 1, "positiva": 2}}), encoding="utf-8")
            pares, proc, _ = cargar_pares_desarrollo(csv, man)
            self.assertEqual(sorted(pares["particion"]), ["train", "val"])
            csv.write_text("alterado", encoding="utf-8")
            with self.assertRaises(ValueError):
                cargar_pares_desarrollo(csv, man)

    def test_representacion_aspecto(self):
        import pandas as pd
        from cx_tesis.polaridad import RepresentacionAspecto
        X = pd.DataFrame({"Comentario": ["pago rapido", "pago lento", "trato amable"],
                          "etiqueta": ["cat_a", "sub_a_b", "cat_c"], "etiqueta_padre": ["", "cat_a", ""]})
        r1 = RepresentacionAspecto({"min_df": 1}).fit(X)
        self.assertEqual(r1.transform(X).shape, (3, 5 + 3))           # 5 palabras + 3 etiquetas
        r3 = RepresentacionAspecto({"min_df": 1}, interaccion=True).fit(X)
        M = r3.transform(X).toarray()
        self.assertEqual(M.shape, (3, 5 + 3 + 5 * 2))                 # + 2 bloques de padre (cat_a, cat_c)
        bloque_a, bloque_c = M[:, 8:13], M[:, 13:18]
        np.testing.assert_allclose(bloque_a[:2], M[:2, :5])           # pares de cat_a (incl. su sub) en el bloque A
        self.assertEqual(bloque_a[2].sum(), 0)
        np.testing.assert_allclose(bloque_c[2], M[2, :5])
        with self.assertRaises(KeyError):
            r1.transform(pd.DataFrame({"Comentario": ["x"], "etiqueta": ["cat_z"], "etiqueta_padre": [""]}))

    def test_soporte_y_por_aspecto_e_inferir_rl(self):
        import pandas as pd
        from sklearn.linear_model import LogisticRegression
        from sklearn.pipeline import Pipeline
        from cx_tesis.polaridad import (RepresentacionAspecto, inferir_rl, metricas_por_aspecto,
                                        replicas_sin_soporte)
        y = np.array([0, 0, 2, 2, 1, 2])
        _, sop = bootstrap_agrupado(y, {"m": y}, grupos=[0, 0, 1, 1, 2, 2], replicas=50, semilla=3, devolver_soporte=True)
        self.assertEqual(sop.shape, (50, 3))
        sin = replicas_sin_soporte(sop)
        self.assertGreater(sin["neutra"], 0)                    # el único grupo con neutra falta en algunas réplicas
        df = pd.DataFrame({"etiqueta": ["a", "a", "b", "b", "a", "b"], "codigo": ["A", "A", "B", "B", "A", "B"],
                           "ResponseID": ["r1", "r2", "r3", "r4", "r5", "r6"]})
        t = metricas_por_aspecto(df, y, y, min_pares=2, min_por_clase=1)
        self.assertEqual(list(t["macro_f1_clases_presentes"]), [1.0, 1.0])
        X = pd.DataFrame({"Comentario": ["muy bueno", "muy malo", "normal", "bueno", "malo", "regular"],
                          "etiqueta": ["cat_a"] * 6, "etiqueta_padre": [""] * 6})
        pipe = Pipeline([("rep", RepresentacionAspecto({"min_df": 1})), ("rl", LogisticRegression())]).fit(X, [2, 0, 1, 2, 0, 1])
        p = inferir_rl(pipe, X.assign(extra=1))
        self.assertEqual(p.shape, (6, 3))
        np.testing.assert_allclose(p.sum(1), 1.0)

    def test_ficha_reproducible(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            f = nueva_ficha("P2", "rl", "x", id_experimento="e1")
            f["entorno"] = {"fecha": "2026-01-01", "python": "3.12"}
            self.assertEqual(guardar_ficha_reproducible(f, d, "f")["json"], "creado")
            f["entorno"]["fecha"] = "2026-02-02"
            self.assertIn("sin cambios", guardar_ficha_reproducible(f, d, "f")["json"])
            f["entorno"]["python"] = "3.13"
            with self.assertRaises(FileExistsError):
                guardar_ficha_reproducible(f, d, "f")


if __name__ == "__main__":
    unittest.main()
