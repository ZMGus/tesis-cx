"""Pruebas unitarias con datos sintéticos (sin datos reales)."""
import ast
import inspect
import json
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from cx_tesis import preparacion, procedencia, rutas  # noqa: E402


def _funcion_del_notebook(nombre):
    nb = json.loads((RAIZ / "Preparacion_comentarios_CX.ipynb")
                    .read_text(encoding="utf-8"))
    for celda in nb["cells"]:
        if celda["cell_type"] != "code":
            continue
        fuente = "".join(celda["source"])
        if f"def {nombre}(" in fuente:
            for nodo in ast.parse(fuente).body:
                if isinstance(nodo, ast.FunctionDef) and nodo.name == nombre:
                    return nodo
    raise AssertionError(f"{nombre} no está en el notebook")


def _funcion_del_modulo(nombre):
    fuente = inspect.getsource(getattr(preparacion, nombre))
    return ast.parse(fuente).body[0]


class TestEquivalenciaNotebook(unittest.TestCase):
    def test_limpiar_texto_ast(self):
        self.assertEqual(ast.dump(_funcion_del_notebook("limpiar_texto")),
                         ast.dump(_funcion_del_modulo("limpiar_texto")))

    def test_anonimizar_texto_ast(self):
        self.assertEqual(ast.dump(_funcion_del_notebook("anonimizar_texto")),
                         ast.dump(_funcion_del_modulo("anonimizar_texto")))


class TestLimpiar(unittest.TestCase):
    def test_vacios(self):
        self.assertEqual(preparacion.limpiar_texto(None), "")
        self.assertEqual(preparacion.limpiar_texto(np.nan), "")
        self.assertEqual(preparacion.limpiar_texto("..."), "")
        self.assertEqual(preparacion.limpiar_texto("123"), "")

    def test_espacios_tildes_y_no(self):
        self.assertEqual(preparacion.limpiar_texto("  mala   atención  "),
                         "mala atención")
        self.assertEqual(preparacion.limpiar_texto(" no "), "no")


class TestAnonimizar(unittest.TestCase):
    def test_marcadores(self):
        correo = "usuario" + "@" + "ejemplo" + ".cl"
        rut = "12" + "." + "345" + "." + "678" + "-" + "5"
        tel = "9" + "12345678"
        t = f"escribir a {correo} rut {rut} fono {tel}"
        r = preparacion.anonimizar_texto(t)
        self.assertIn("[CORREO]", r)
        self.assertIn("[RUT]", r)
        self.assertIn("[TELEFONO]", r)
        self.assertNotIn(correo, r)
        self.assertNotIn(rut, r)
        self.assertNotIn(tel, r)


def _nueva_juguete():
    return pd.DataFrame({
        "ResponseId": ["a1", "a2", "a3", "a4", "a5"],
        "QID1": ["2", "5", "7", "7", ""],
        "QID4": ["malo", "", "x4", "", ""],
        "QID39": ["", "regular", "", "", ""],
        "QID40": ["", "", "bueno", "excelente", "..."],
    })


class TestResolucion(unittest.TestCase):
    def setUp(self):
        self.cruda = _nueva_juguete()
        self.resuelta = self.cruda.copy()
        self.resuelta.loc[2, "QID4"] = ""  # a3 conserva QID40

    def test_derivar(self):
        res = procedencia.derivar_resolucion_multicampo(self.cruda,
                                                        self.resuelta,
                                                        estricto=True)
        self.assertEqual(len(res), 1)
        self.assertEqual(res.loc[0, "ResponseID"], "a3")
        self.assertEqual(res.loc[0, "campo_conservado"], "QID40")
        self.assertEqual(res.loc[0, "campos_descartados"], "QID4")
        res = procedencia.agregar_regla_tesis(res, self.cruda)
        self.assertEqual(res.loc[0, "nota"], "7")
        self.assertTrue(res.loc[0, "coincide_regla_tesis"])

    def test_derivar_estricto_falla(self):
        mala = self.cruda.copy()
        mala.loc[2, ["QID4", "QID40"]] = ""
        with self.assertRaises(ValueError):
            procedencia.derivar_resolucion_multicampo(self.cruda, mala,
                                                      estricto=True)

    def test_regla(self):
        r = procedencia.regla_tesis_campo
        self.assertEqual([r(n) for n in "1234"], ["QID4"] * 4)
        self.assertEqual(r("5"), "QID39")
        self.assertEqual(r("6"), "QID40")
        self.assertEqual(r("7"), "QID40")
        self.assertIsNone(r("8"))
        self.assertIsNone(r(""))

    def test_aplicar_no_muta(self):
        res = pd.DataFrame({"ResponseID": ["a3"], "campo_conservado": ["QID40"],
                            "campos_descartados": ["QID4"]})
        original = self.cruda.copy()
        out = procedencia.aplicar_resolucion(self.cruda, res)
        pd.testing.assert_frame_equal(self.cruda, original)
        self.assertEqual(out.loc[2, "QID4"], "")
        self.assertEqual(out.loc[2, "QID40"], "bueno")
        diff = (out.values != original.values).sum()
        self.assertEqual(int(diff), 1)


class TestDesglose(unittest.TestCase):
    def test_conteos(self):
        d = procedencia.desglose_conteos(
            _nueva_juguete(), ["QID4", "QID39", "QID40"],
            preparacion.limpiar_texto)
        self.assertEqual(d["registros"], 5)
        self.assertEqual(d["crudos_por_campo"],
                         {"QID4": 2, "QID39": 1, "QID40": 3})
        self.assertEqual(d["crudos_total"], 6)
        self.assertEqual(d["registros_con_1_o_mas"], 5)
        self.assertEqual(d["registros_con_mas_de_1"], 1)
        self.assertEqual(d["limpios_total"], 5)
        self.assertEqual(d["sin_letras"], 1)
        self.assertEqual(d["registros_con_mas_de_1_tras_limpieza"], 1)

    def test_tabla_nota_campo(self):
        t = procedencia.tabla_nota_campo(_nueva_juguete(),
                                         ["QID4", "QID39", "QID40"], "QID1")
        self.assertEqual(int(t.loc["7", "QID40"]), 2)
        self.assertEqual(int(t.loc["2", "QID4"]), 1)


class TestComparaciones(unittest.TestCase):
    def test_comparar_celdas(self):
        a = pd.DataFrame({"ResponseID": ["x", "y"], "c": ["1", "2"]})
        b = pd.DataFrame({"ResponseID": ["x", "y"], "c": ["1", "3"]})
        r = procedencia.comparar_celdas(a, b)
        self.assertTrue(r["mismo_orden"])
        self.assertEqual(r["diferencias_por_columna"], {"c": 1})

    def test_sha256(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "f.bin"
            p.write_bytes(b"abc")
            self.assertTrue(procedencia.sha256_archivo(p).startswith("ba7816bf"))


class TestRutas(unittest.TestCase):
    def test_raiz(self):
        self.assertTrue((rutas.raiz_proyecto() / "src" / "cx_tesis").is_dir())
        self.assertEqual(rutas.raiz_proyecto(Path(__file__)), RAIZ)


if __name__ == "__main__":
    unittest.main()
