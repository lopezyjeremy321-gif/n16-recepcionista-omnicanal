"""Pruebas de N16: contraste de los tokens, calculadora JS = Python (con node), reglas de la calculadora, supuestos marcados,
onboarding (plantilla sin errores ni avisos; archivos de PP17 sin errores), cifras de la página = PP17, palabras prohibidas,
correos privados y que nada en el repo envía mensajes."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from recepcionista.calculadora import CAMPOS, LIMITES, PLANES, SEMANAS_MES, SUPUESTOS, calcular
from recepcionista.onboarding import validar, validar_archivo

ROOT = Path(__file__).resolve().parent.parent
PP17 = ROOT.parent / "pp17-recepcionista-omnicanal"


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#16140f", "#f7f4ec"), "texto tarjeta": ("#16140f", "#fffdf8"), "apagado": ("#4d4a40", "#f7f4ec"), "apagado tarjeta": ("#4d4a40", "#fffdf8"),
         "enlace": ("#9b1c5a", "#f7f4ec"), "enlace tarjeta": ("#9b1c5a", "#fffdf8"), "peligro": ("#a3201a", "#fffdf8"), "supuesto": ("#7a1446", "#fbe3ef"),
         "tabla cabecera": ("#16140f", "#ece6d8"), "preset activo": ("#f2f6ef", "#10231b"),
         "héroe": ("#f2f6ef", "#10231b"), "héroe apagado": ("#c5d4c9", "#10231b"), "héroe lima": ("#c9f27a", "#10231b"), "botón": ("#0b1a14", "#c9f27a"),
         "burbuja cliente": ("#0b1a14", "#c9f27a"), "burbuja bot": ("#eef3ec", "#1e3a2d"), "cita en burbuja": ("#dcf7a8", "#1e3a2d"), "evento": ("#c5d4c9", "#0b1a14"),
         "oscuro texto": ("#eef3ec", "#0b1410"), "oscuro tarjeta": ("#eef3ec", "#121f19"), "oscuro apagado": ("#c3cfc6", "#121f19"), "oscuro enlace": ("#c9f27a", "#0b1410"),
         "oscuro enlace tarjeta": ("#c9f27a", "#121f19"), "oscuro peligro": ("#ff9e96", "#121f19"), "oscuro supuesto": ("#f8c3dc", "#3a1428"),
         "oscuro tabla cabecera": ("#eef3ec", "#18291f"), "oscuro preset activo": ("#0b1a14", "#c9f27a"), "oscuro héroe": ("#f2f6ef", "#081310"), "oscuro evento": ("#c5d4c9", "#050d0a")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)

    def test_pares_existen_en_css(self):
        css = (ROOT / "web" / "site.css").read_text(encoding="utf-8").lower()
        for k, (a, b) in PARES.items():
            self.assertIn(a.lower(), css, k)
            self.assertIn(b.lower(), css, k)


class Calculadora(unittest.TestCase):
    CASOS = [[SUPUESTOS[k][c] for c in CAMPOS] + [p] for k in SUPUESTOS for p in PLANES] + [
        [0, 0, 0, 0, 0, 0, "esencial"], [2000, 100, 100, 100, 100000, 100, "completo"], [5000, 150, -5, 30, -10, 200, "nada"],
        ["", "abc", None, "12.5", "Infinity", "35", "esencial"], [33, 17, 41, 23, 777, 29, "completo"], [7, 9.5, 13.3, 11.1, 123.45, 55.5, "esencial"],
        [1000, 50, 80, 50, 1000, 50, "completo"]]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        c = {"PLANES": PLANES, "LIMITES": LIMITES, "SEMANAS_MES": SEMANAS_MES}
        js = (f"const N16=require({json.dumps(str(ROOT / 'web' / 'calculadora.js'))});const c={json.dumps(c)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(a=>N16.calcular(c,...a))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        py = [calcular(*x[:6], plan=x[6]) for x in self.CASOS]
        self.assertEqual(out, py)

    def test_reglas(self):
        r = calcular(40, 25, 40, 30, 450, 35, plan="esencial")
        self.assertEqual(r["perdidas_mes"], 43.3)            # 40 × 25 % × 4,33
        self.assertEqual(r["conversaciones_mes"], 17.3)
        self.assertEqual(r["ingresos_mes"], 2338)
        self.assertEqual(r["neto_mes"], 818 - 199)
        self.assertEqual(r["meses_montaje"], 1.0)
        cero = calcular(plan="completo")
        self.assertIsNone(cero["meses_montaje"])
        self.assertIsNone(cero["trabajos_equilibrio"])
        self.assertEqual(cero["neto_mes"], -299)
        self.assertTrue(calcular(2000, 100, 100, 0, 0, 0)["supera_conversaciones"])
        self.assertEqual(calcular(5000, 150, 100, 100, 1, 100)["perdidas_mes"], calcular(2000, 100, 100, 100, 1, 100)["perdidas_mes"])  # acotado

    def test_precios_en_rango_de_la_lista_auditada(self):
        for p in PLANES.values():
            self.assertTrue(600 <= p["montaje"] <= 1200 and 199 <= p["mensual"] <= 299, p)

    def test_supuestos_marcados_en_pagina(self):
        for f, marca in (("site/whatsapp-sms-receptionist/index.html", "assumption"), ("site/es/recepcionista-whatsapp-sms/index.html", "supuesto")):
            p = ROOT / f
            if not p.exists():
                self.skipTest("falta site/: ejecute scripts/build_site.py")
            h = p.read_text(encoding="utf-8")
            self.assertEqual(h.count('class="sup"'), len(CAMPOS), f)
            self.assertIn(marca, h.lower())


class Onboarding(unittest.TestCase):
    def test_plantilla_limpia(self):
        e, a = validar_archivo(ROOT / "negocio" / "plantillas" / "NEGOCIO-PLANTILLA.yaml")
        self.assertEqual((e, a), ([], []))

    def test_archivos_de_pp17_sin_errores(self):
        if not PP17.exists():
            self.skipTest("pp17 no está al lado")
        for f in ("hvac", "dental"):
            e, _ = validar_archivo(PP17 / "recepcion" / "negocios" / f"{f}.yaml")
            self.assertEqual(e, [], f)

    def test_detecta_fallos(self):
        import yaml
        d = yaml.safe_load((ROOT / "negocio" / "plantillas" / "NEGOCIO-PLANTILLA.yaml").read_text(encoding="utf-8"))
        d["consentimiento"]["primer_mensaje_es"] = "Hola, ¿en qué le ayudo?"
        d["prohibido"]["patron"] = "\x08demanda"          # «\b» entre comillas dobles en YAML
        del d["urgencias"]["seguridad"]
        d["agenda"]["horas"] = ["9am"]
        e, _ = validar(d)
        texto = " | ".join(e)
        for x in ("STOP", "identificar", "prohibido.patron", "seguridad", "HH:MM"):
            self.assertIn(x, texto)


class CifrasPP17(unittest.TestCase):
    def test_instantanea_igual_a_pp17(self):
        res = PP17 / "verificacion" / "resultados.json"
        if not res.exists():
            self.skipTest("pp17 no está al lado")
        r = json.loads(res.read_text(encoding="utf-8"))["control"]
        snap = json.loads((ROOT / "datos" / "pp17.json").read_text(encoding="utf-8"))["control"]
        for k, v in snap.items():
            self.assertEqual(v, r[k], k)


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "recepcionista", "site", "datos"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css", ".yaml", ".json"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)

    def test_nada_envia_mensajes(self):
        """Ningún código del repo llama a APIs de mensajería: todo queda como borrador."""
        patron = re.compile(r"api\.twilio\.com|graph\.facebook\.com|smtplib|sendgrid|messages\.create", re.I)
        for base in ("recepcionista", "scripts", "web"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".py", ".js"):
                    self.assertIsNone(patron.search(p.read_text(encoding="utf-8")), p.name)


if __name__ == "__main__":
    unittest.main()
