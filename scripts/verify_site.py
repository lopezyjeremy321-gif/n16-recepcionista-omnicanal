"""Verificación de N16: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil 390 px sin scroll horizontal;
la calculadora usada de verdad (botón de ejemplo + valores propios escritos en los campos, en ES y EN) comparada con Python;
hallmark con la conversación real de PP17 y sus cifras; documentos servidos. Puerto 4680 (rango de N16: 4680–4689).
Salida: verificacion/sitio.json y verificacion/resultados.json. Uso: .venv/Scripts/python.exe scripts/verify_site.py"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from recepcionista.calculadora import CAMPOS, SUPUESTOS, calcular  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/whatsapp-sms-receptionist/", "/es/recepcionista-whatsapp-sms/", "/", "/es/")
SALIDAS = ("perdidas", "conversaciones", "trabajos", "ingresos", "ganancia", "mensual", "neto", "montaje", "equilibrio")
PUERTO = 4680


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def numero(txt: str, es: bool):
    """«US$2.338» / «43,3» (ES) o «US$2,338» / «43.3» (EN) → número; None si no hay cifra."""
    neg = txt.strip().startswith("−") or txt.strip().startswith("-")
    m = re.search(r"[\d.,]+", txt)
    if not m:
        return None
    s = m.group(0)
    s = s.replace(".", "").replace(",", ".") if es else s.replace(",", "")
    v = float(s)
    return -v if neg else v


def comparar(pagina: dict, py: dict, es: bool) -> bool:
    claves = {"perdidas": "perdidas_mes", "conversaciones": "conversaciones_mes", "trabajos": "trabajos_mes", "ingresos": "ingresos_mes",
              "ganancia": "ganancia_mes", "mensual": "mensual", "neto": "neto_mes", "montaje": "meses_montaje", "equilibrio": "trabajos_equilibrio"}
    for k, kp in claves.items():
        v = numero(pagina[k], es)
        if py[kp] is None:
            if v is not None:
                return False
        elif v is None or abs(v - py[kp]) > 1e-9:
            return False
    return True


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS[:2]:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            ctx.close()

        og = b.new_context(viewport={"width": 1600, "height": 840}, device_scale_factor=0.75)
        pg = og.new_page()
        pg.goto(base + PAGINAS[0])
        pg.screenshot(path=str(ROOT / "web" / "og.png"))
        og.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        leer = lambda: {k: pg.inner_text(f"#o-{k}") for k in SALIDAS}
        casos = {}
        # ES: estado inicial (contratista, plan Completo)
        pg.goto(base + PAGINAS[1])
        s0 = SUPUESTOS["contratista"]
        casos["es_inicial"] = {"pagina": leer(), "python": calcular(*[s0[c] for c in CAMPOS], plan="completo")}
        # ES: botón de ejemplo «dental»
        pg.click('[data-preset="dental"]')
        sd = SUPUESTOS["dental"]
        casos["es_ejemplo_dental"] = {"pagina": leer(), "python": calcular(*[sd[c] for c in CAMPOS], plan="completo"),
                                      "aria_pressed": pg.get_attribute('[data-preset="dental"]', "aria-pressed"),
                                      "campo_ticket": pg.input_value("#f-ticket")}
        # ES: valores propios escritos por el «dueño» + plan Esencial
        propios = {"contactos_semana": "55", "pct_perdidas": "20", "pct_responden": "45", "pct_cierre": "25", "ticket": "380", "pct_margen": "30"}
        for k, v in propios.items():
            pg.fill(f"#f-{k}", v)
        pg.select_option("#f-plan", "esencial")
        casos["es_propios"] = {"pagina": leer(), "python": calcular(*[propios[c] for c in CAMPOS], plan="esencial")}
        ejemplo_se_desmarca = pg.locator('[data-preset][aria-pressed="true"]').count() == 0
        pg.locator("#calc-s").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "calculadora.png"))
        # ES: volumen que supera el plan → aparece el aviso
        pg.fill("#f-contactos_semana", "2000")
        pg.fill("#f-pct_perdidas", "100")
        pg.fill("#f-pct_responden", "100")
        aviso_visible = pg.is_visible("#o-aviso")
        # ES: ganancia cero → «No con estos números» y neto negativo en rojo
        pg.fill("#f-pct_cierre", "0")
        sin_recuperar = {"montaje": pg.inner_text("#o-montaje"), "neto_negativo": "negativo" in (pg.get_attribute("#o-neto", "class") or "")}
        # EN: inmobiliaria
        pg.goto(base + PAGINAS[0])
        pg.click('[data-preset="inmobiliaria"]')
        si = SUPUESTOS["inmobiliaria"]
        casos["en_ejemplo_inmobiliaria"] = {"pagina": leer(), "python": calcular(*[si[c] for c in CAMPOS], plan="completo")}
        hallmark = {"burbujas": pg.locator(".hilo li").count(), "cifras": pg.locator(".stats dd").all_inner_texts(), "enlace_pp17": pg.locator('a[href^="https://pp17-recepcionista-omnicanal"]').count()}
        pg.goto(base + PAGINAS[1])
        hallmark["es_sms_llamada_perdida"] = pg.locator(".hilo .evento").count() == 1 and "STOP" in pg.inner_text(".hilo")
        archivos = {}
        for f in ("/docs/A2P-10DLC-TCPA.md", "/docs/LEY-172-13-DATOS.md", "/docs/CONTRATO.md", "/docs/CUESTIONARIO-ONBOARDING.md", "/docs/plantillas/NEGOCIO-PLANTILLA.yaml"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 500
        ctx.close()

        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        pg.locator("#calc-s").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "movil-calculadora.png"))
        b.close()
    s.shutdown()

    for k, c in casos.items():
        c["igual"] = comparar(c["pagina"], c["python"], es=k.startswith("es"))
    out.update({"calculadora": casos, "aviso_supera_plan": aviso_visible, "ejemplo_se_desmarca": ejemplo_se_desmarca, "sin_recuperar": sin_recuperar, "hallmark": hallmark, "archivos": archivos, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    snap = json.loads((ROOT / "datos" / "pp17.json").read_text(encoding="utf-8"))
    res = {"fecha": "2026-12-02", "calculadora": {k: {"pagina": c["pagina"], "python": c["python"], "igual": c["igual"]} for k, c in casos.items()},
           "pp17_control_mostrado": snap["control"], "hallmark": hallmark, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]),
           "errores_js": len(errores), "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")},
           "nota": "Los valores de la calculadora son supuestos de demostración, no datos de mercado. Ningún mensaje real se envió: no hay cuentas de WhatsApp ni Twilio."}
    res["criterios"] = {
        "calculadora_igual_que_python_en_4_casos": all(c["igual"] for c in casos.values()),
        "boton_de_ejemplo_rellena_campos": casos["es_ejemplo_dental"]["aria_pressed"] == "true" and casos["es_ejemplo_dental"]["campo_ticket"] == str(SUPUESTOS["dental"]["ticket"]),
        "editar_un_campo_desmarca_el_ejemplo": ejemplo_se_desmarca,
        "aviso_al_superar_conversaciones_del_plan": aviso_visible,
        "sin_ganancia_dice_que_no_se_recupera": sin_recuperar["neto_negativo"] and not re.search(r"\d", sin_recuperar["montaje"]),
        "hallmark_con_datos_reales_de_pp17": hallmark["burbujas"] >= 6 and len(hallmark["cifras"]) == 3 and hallmark["es_sms_llamada_perdida"],
        "enlaza_la_prueba_pp17": hallmark["enlace_pp17"] >= 1,
        "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["criterios"], ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))
    if not res["pruebas"]["ok"]:
        print(pruebas.stderr[-3000:])


if __name__ == "__main__":
    main()
