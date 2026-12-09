"""Pruebas sintéticas de las utilidades de E3 (jerarquía, métricas y guardado)."""
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from cx_tesis import modelado as M  # noqa: E402

ETQ = ["cat_a", "sub_a_x", "sub_a_y", "cat_b", "sub_b_z"]


class TestJerarquia(unittest.TestCase):
    def test_mapa_por_prefijo(self):
        self.assertEqual(M.jerarquia(ETQ), {"sub_a_x": "cat_a", "sub_a_y": "cat_a",
                                            "sub_b_z": "cat_b"})

    def test_padre_ausente_o_ambiguo_lanza_error(self):
        for etq in (["cat_a", "sub_q_x"], ["cat_b", "cat_b_c", "sub_b_c_z"]):
            with self.assertRaises(ValueError):
                M.jerarquia(etq)

    def test_aplicar_activa_padre_y_no_modifica_entrada(self):
        Y = np.array([[0, 1, 0, 0, 0], [0, 0, 0, 0, 1], [1, 0, 0, 1, 0]])
        original = Y.copy()
        Z = M.aplicar_jerarquia(Y, ETQ)
        np.testing.assert_array_equal(Y, original)
        np.testing.assert_array_equal(Z[0], [1, 1, 0, 0, 0])
        np.testing.assert_array_equal(Z[1], [0, 0, 0, 1, 1])
        np.testing.assert_array_equal(Z[2], Y[2])
        self.assertEqual(M.violaciones_jerarquia(Y, ETQ), 2)
        self.assertEqual(M.violaciones_jerarquia(Z, ETQ), 0)


class TestMetricas(unittest.TestCase):
    def test_valores_conocidos(self):
        etq = ["cat_a", "cat_b"]
        Y_true = np.array([[1, 0], [1, 1], [0, 0], [0, 1]])
        Y_pred = np.array([[1, 0], [0, 1], [1, 0], [0, 1]])
        agr, por = M.metricas_multietiqueta(Y_true, Y_pred, etq)
        # TP=3, FP=1, FN=1 -> micro P=R=F1=0.75; 2 errores / 8 celdas
        self.assertAlmostEqual(agr["micro_f1"], 0.75)
        self.assertAlmostEqual(agr["hamming_loss"], 0.25)
        self.assertAlmostEqual(agr["exact_match"], 0.5)
        self.assertEqual(por["soporte"].tolist(), [2, 2])
        self.assertEqual(por["predichos"].tolist(), [2, 2])
        self.assertAlmostEqual(agr["macro_f1"], por["f1"].mean(), places=4)


class TestTablaMarkdown(unittest.TestCase):
    def test_formato(self):
        import pandas as pd
        df = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})
        self.assertEqual(M.tabla_markdown(df), "| a | b |\n|---|---|\n| 1 | x |\n| 2 | y |")


class TestGuardado(unittest.TestCase):
    def test_no_sobrescribe(self):
        with tempfile.TemporaryDirectory() as d:
            ruta = Path(d) / "r.json"
            self.assertEqual(M.guardar_sin_sobrescribir("a", ruta), "creado")
            self.assertEqual(M.guardar_sin_sobrescribir("a", ruta), "sin cambios")
            with self.assertRaises(FileExistsError):
                M.guardar_sin_sobrescribir("b", ruta)
            self.assertEqual(ruta.read_text(encoding="utf-8"), "a")


if __name__ == "__main__":
    unittest.main()
