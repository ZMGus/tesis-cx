"""Pruebas de particiones E2 (sintéticas, más una comprobación con la base real en memoria)."""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from cx_tesis import particiones as P  # noqa: E402


def _base_sintetica(n=400, n_etq=5, semilla=0):
    rng = np.random.default_rng(semilla)
    etq = [f"cat_{i}" for i in range(n_etq)]
    y = (rng.random((n, n_etq)) < 0.25).astype("int8")
    textos = [f"comentario numero {i}" for i in range(n)]
    for i in range(0, 60, 3):          # duplicados con tildes/mayúsculas distintas
        textos[i + 1] = textos[i].upper() + "!"
        textos[i + 2] = "  " + textos[i] + " "
    base = pd.DataFrame({P.COL_ID: [f"R_{i}" for i in range(n)], P.COL_TEXTO: textos})
    for j, e in enumerate(etq):
        base[e] = y[:, j]
    return base, etq


class TestNormalizacion(unittest.TestCase):
    def test_equivalentes(self):
        self.assertEqual(P.normalizar_texto("  ¡Atención RÁPIDA!! "),
                         P.normalizar_texto("atencion rapida"))


class TestParticionSintetica(unittest.TestCase):
    def setUp(self):
        self.base, self.etq = _base_sintetica()
        self.asig = P.particionar(self.base, self.etq)

    def test_cada_registro_una_vez(self):
        self.assertEqual(len(self.asig), len(self.base))
        self.assertTrue(self.asig[P.COL_ID].is_unique)

    def test_sin_fuga_por_duplicados(self):
        P.verificar_asignacion(self.base, self.asig)
        self.assertGreater(self.asig.groupby("grupo_id").size().max(), 1)

    def test_reproducible(self):
        otra = P.particionar(self.base, self.etq)
        pd.testing.assert_frame_equal(self.asig, otra)

    def test_semilla_distinta_cambia(self):
        otra = P.particionar(self.base, self.etq, semilla=7)
        self.assertFalse((self.asig["particion"] == otra["particion"]).all())

    def test_tamanos_aproximados(self):
        frac = self.asig["particion"].value_counts(normalize=True)
        for p, esperado in P.PROPORCIONES.items():
            self.assertAlmostEqual(frac[p], esperado, delta=0.04)

    def test_no_altera_etiquetas(self):
        antes = self.base[self.etq].copy()
        P.particionar(self.base, self.etq)
        pd.testing.assert_frame_equal(antes, self.base[self.etq])

    def test_detecta_fuga(self):
        mala = self.asig.copy()
        g = mala.groupby("grupo_id").size().idxmax()
        idx = mala.index[mala["grupo_id"] == g]
        mala.loc[idx[0], "particion"] = "train"
        mala.loc[idx[1], "particion"] = "test"
        with self.assertRaises(AssertionError):
            P.verificar_asignacion(self.base, mala)


class TestBaseReal(unittest.TestCase):
    @unittest.skipUnless(P.CSV_V085.exists(), "base definitiva no disponible")
    def test_3649_completas_y_17_etiquetas(self):
        base, etq = P.cargar_etiquetadas()
        self.assertEqual(len(base), 3649)
        self.assertEqual(len(etq), 17)
        self.assertEqual(sum(e.startswith("cat_") for e in etq), 9)
        self.assertEqual(sum(e.startswith("sub_") for e in etq), 8)
        a1 = P.particionar(base, etq)
        a2 = P.particionar(base, etq)
        P.verificar_asignacion(base, a1)
        pd.testing.assert_frame_equal(a1, a2)


class TestPersistencia(unittest.TestCase):
    @unittest.skipUnless(P.CSV_PARTICIONES.exists(), "particiones aún no generadas")
    def test_hash_y_recarga(self):
        asig = P.cargar_particiones()
        base, _ = P.cargar_etiquetadas()
        P.verificar_asignacion(base, asig)

    @unittest.skipUnless(P.CSV_PARTICIONES.exists(), "particiones aún no generadas")
    def test_no_sobrescribe(self):
        with self.assertRaises(FileExistsError):
            P.generar_particiones()


if __name__ == "__main__":
    unittest.main()
