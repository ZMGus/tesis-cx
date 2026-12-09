"""Pruebas sintéticas de cx_tesis.registro_experimentos."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cx_tesis.registro_experimentos import (BLOQUES, entorno, guardar_ficha,  # noqa: E402
                                            nueva_ficha, serializar)


class TestRegistro(unittest.TestCase):
    def test_nueva_ficha_bloques_vacios(self):
        f = nueva_ficha("P2", "rl", "prueba", id_experimento="x1")
        self.assertEqual(f["id_experimento"], "x1")
        for b in BLOQUES:
            self.assertIsNone(f[b])

    def test_serializar_tipos(self):
        datos = {"a": np.int64(3), "b": (1, 2), "c": np.float32(0.5), "d": int, 1: {"e": None}}
        s = serializar(datos)
        self.assertEqual(s, {"a": 3, "b": [1, 2], "c": 0.5, "d": "builtins.int", "1": {"e": None}})
        json.dumps(s)

    def test_entorno_sin_rutas(self):
        e = entorno(semillas={"global": 42})
        self.assertEqual(e["semillas"], {"global": 42})
        self.assertNotIn("Users", json.dumps(e))

    def test_guardar_no_sobrescribe(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            f = nueva_ficha("P2", "rl", "prueba", id_experimento="x1")
            self.assertEqual(guardar_ficha(f, d, "ficha"), {"json": "creado", "md": "creado"})
            self.assertEqual(guardar_ficha(f, d, "ficha"), {"json": "sin cambios", "md": "sin cambios"})
            f["descripcion"] = "otra"
            with self.assertRaises(FileExistsError):
                guardar_ficha(f, d, "ficha")


if __name__ == "__main__":
    unittest.main()
