"""Pruebas sintéticas del flujo integrado (sin modelos): binarización, jerarquía, pares y formato ancho."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cx_tesis.integracion import a_formato_ancho, construir_pares, predecir_tematico  # noqa: E402

ET = ["cat_a", "sub_a_x", "cat_b"]
TAX = {"cat_a": {"codigo": "C01", "nombre": "A", "padre": None}, "sub_a_x": {"codigo": "C01.1", "nombre": "X", "padre": "cat_a"},
       "cat_b": {"codigo": "C02", "nombre": "B", "padre": None}}
DESC = {"cat_a": "A", "sub_a_x": "A > X", "cat_b": "B"}


class TestIntegracion(unittest.TestCase):
    def test_binarizacion_estricta_y_jerarquia(self):
        S = np.array([[0.5, 0.2, 0.7], [0.1, 0.9, 0.0], [0.4, 0.3, 0.2]])
        Y = predecir_tematico(S, [0.5] * 3, ET)
        np.testing.assert_array_equal(Y, [[0, 0, 1], [1, 1, 0], [0, 0, 0]])   # 0,5 no supera 0,5; la sub activa su padre

    def test_pares_casos(self):
        ids, textos = ["r1", "r2", "r3", "r4"], ["t1", "t2", "t3", "t4"]
        # r1 una categoría; r2 varias; r3 padre + sub; r4 ninguna
        Y = np.array([[1, 0, 0], [1, 0, 1], [1, 1, 0], [0, 0, 0]])
        S = Y * 0.9
        p = construir_pares(ids, textos, Y, S, ET, TAX, DESC)
        self.assertEqual(len(p), int(Y.sum()))
        self.assertNotIn("r4", set(p["ResponseID"]))                         # sin etiquetas: sin pares ni categorías artificiales
        self.assertFalse(p.duplicated(["ResponseID", "etiqueta"]).any())
        self.assertEqual(p.loc[p["ResponseID"] == "r2", "etiqueta"].tolist(), ["cat_a", "cat_b"])   # orden oficial
        r3 = p[p["ResponseID"] == "r3"].set_index("etiqueta")
        self.assertEqual(r3.loc["sub_a_x", "etiqueta_padre"], "cat_a")
        self.assertEqual(r3.loc["sub_a_x", "aspecto"], "A > X")
        self.assertTrue((p.groupby("ResponseID")["Comentario"].nunique() == 1).all())

    def test_ancho_y_polaridades_independientes(self):
        largo = pd.DataFrame({"ResponseID": ["r1", "r1", "r2"], "etiqueta": ["cat_a", "sub_a_x", "cat_b"],
                              "polaridad_pred": ["positiva", "negativa", "neutra"]})
        a = a_formato_ancho(largo, ["r1", "r2", "r3"], ET).set_index("ResponseID")
        self.assertEqual((a.loc["r1", "pol_cat_a"], a.loc["r1", "pol_sub_a_x"]), ("positiva", "negativa"))  # sin herencia
        self.assertEqual(a.loc["r3", "n_aspectos"], 0)
        self.assertEqual(a.loc["r3", "pol_cat_b"], "")
        self.assertEqual(int(a["n_aspectos"].sum()), len(largo))

    def test_dimensiones(self):
        with self.assertRaises(ValueError):
            construir_pares(["r1"], ["t"], np.zeros((2, 3)), np.zeros((2, 3)), ET, TAX, DESC)


if __name__ == "__main__":
    unittest.main()
