"""Genera site/: /whatsapp-sms-receptionist/ (EN, también en /) y /es/recepcionista-whatsapp-sms/ (ES, también en /es/).
Cabecera «hallmark»: una conversación REAL grabada del motor de PP17 (llamada perdida → SMS → cita) y las cifras REALES de su
set de control. Secciones: para quién, cómo funciona, calculadora de llamadas perdidas → ingresos, precios, onboarding
(glosario, FAQ, servicios), A2P 10DLC + TCPA, Ley 172-13, documentos y preguntas.
Uso: .venv/Scripts/python.exe scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from recepcionista.calculadora import CAMPOS, LIMITES, PLANES, SEMANAS_MES, SUPUESTOS  # noqa: E402

SITE = ROOT / "site"
PP17_DIR = ROOT.parent / "pp17-recepcionista-omnicanal"
SNAP = ROOT / "datos" / "pp17.json"
URL = "https://n16-recepcionista-omnicanal.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n16-recepcionista-omnicanal"
PP17 = "https://pp17-recepcionista-omnicanal.vercel.app"
PP17_REPO = "https://github.com/lopezyjeremy321-gif/pp17-recepcionista-omnicanal"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
RUTAS = {"en": "/whatsapp-sms-receptionist/", "es": "/es/recepcionista-whatsapp-sms/"}
E = html.escape
DOCS = [("A2P-10DLC-TCPA.md", "US SMS: A2P 10DLC and TCPA consent, in plain language (Spanish)", "SMS en EE. UU.: A2P 10DLC y consentimiento TCPA en llano"),
        ("LEY-172-13-DATOS.md", "Dominican Republic: personal data (Law 172-13) (Spanish)", "República Dominicana: datos personales (Ley 172-13)"),
        ("CONTRATO.md", "Service contract template (Spanish)", "Plantilla de contrato de servicio"),
        ("CUESTIONARIO-ONBOARDING.md", "Onboarding questionnaire: glossary, FAQ, services (Spanish)", "Cuestionario de onboarding: glosario, FAQ, servicios"),
        ("plantillas/NEGOCIO-PLANTILLA.yaml", "Business file template (YAML, validated by a script)", "Plantilla del archivo del negocio (YAML, validada por un script)")]


def datos_pp17() -> dict:
    """Lee los resultados y las muestras REALES de PP17 (sin modificarlo) y guarda una instantánea en datos/pp17.json."""
    res, mue = PP17_DIR / "verificacion" / "resultados.json", PP17_DIR / "verificacion" / "muestras.json"
    if res.exists() and mue.exists():
        r = json.loads(res.read_text(encoding="utf-8"))
        m = json.loads(mue.read_text(encoding="utf-8"))["muestras"]
        c = r["control"]
        snap = {"fuente": "pp17-recepcionista-omnicanal/verificacion/{resultados,muestras}.json",
                "control": {k: c[k] for k in ("conversaciones", "respuestas_correctas_con_cita_pct", "escalados_cuando_corresponde_pct", "consejos_prohibidos_dados", "aciertos_total_pct")},
                "control_ms_mediana": c["ms_por_mensaje"]["mediana"], "costo_api_usd": c.get("costo_api_usd", 0.0),
                "desarrollo": {"conversaciones": r["desarrollo"]["conversaciones"], "aciertos_total_pct": r["desarrollo"]["aciertos_total_pct"]},
                "primera_pasada_desarrollo_pct": r["primera_pasada_desarrollo_pct"],
                "hvac": {"nombre": m["hvac"]["nombre"], "llamada_perdida": m["hvac"]["llamada_perdida"], "conversacion": m["hvac"]["conversaciones"][0]},
                "dental": {"nombre": m["dental"]["nombre"], "conversacion": m["dental"]["conversaciones"][0]}}
        SNAP.parent.mkdir(exist_ok=True)
        SNAP.write_text(json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")
    return json.loads(SNAP.read_text(encoding="utf-8"))


D = datos_pp17()
C = D["control"]


def pct(x, es):
    s = f"{x:g}"
    return (s.replace(".", ",") + " %") if es else s + "%"


T = {
    "en": {"other": RUTAS["es"], "ol": "Español", "title": "Bilingual WhatsApp + SMS receptionist for contractors and DR clinics",
           "desc": "Missed-call text-back, answers only from your own price list, booking and human escalation, in Spanish and English. For Hispanic contractors in the US and dental tourism and real estate in the Dominican Republic. From US$600 + US$199/month.",
           "skip": "Skip to content", "tag": "N16 · Omnichannel receptionist",
           "h1": "The call you couldn't pick up becomes a booked visit, in Spanish or English.",
           "hero": "When your crew is on a roof or a patient writes at midnight from New York, the assistant replies on WhatsApp or SMS with your own prices and services, books the visit and hands emergencies to a person. It never gives medical, legal or financial advice, and it honors STOP.",
           "cta": "Run your numbers", "cta2": "Book 15 minutes",
           "fono_h": "Recorded from the engine (PP17 demo)", "fono_canal": "WhatsApp", "fono_cita": "source",
           "stats_h": f"Measured on {C['conversaciones']} control conversations never used for tuning (PP17)",
           "stats": [("respuestas_correctas_con_cita_pct", "correct answers with a citation"), ("escalados_cuando_corresponde_pct", "escalations when needed"), ("consejos_prohibidos_dados", "prohibited advice given")],
           "para_h": "Who it's for", "para": [("Hispanic contractors in the US", "HVAC, plumbing, roofing, electrical, pest control with 2–15 technicians in Florida, Texas, Arizona or California. Missed-call text-back by SMS, emergencies to the on-call tech."),
                                             ("Dental and medical tourism in the DR", "Clinics serving the diaspora and visitors: guide prices, how many days to stay, airport pickup and booking by arrival date. No medical advice, ever."),
                                             ("Real estate for the diaspora (DR/LatAm)", "Questions from New York or Madrid at 11 p.m.: areas, price ranges, requirements and a tour booked in person or by video.")],
           "no_para": "Not for beauty salons, barbershops or small repair shops (they haggle and cancel), and not for US medical clinics (HIPAA is out of scope).",
           "como_h": "How it works", "como": ["A call goes unanswered: the caller gets one text that names your business and says how to opt out.",
                                              "The customer writes in Spanish, English or Spanglish. The assistant answers only from your approved file and cites the section internally.",
                                              "It books the visit in your calendar and sends a reminder the day before.",
                                              "Gas, smoke, water leaks, a baby without AC, a broken tooth, or “I want a person”: it hands the case to your on-call person right away.",
                                              "Every month I re-run your test conversations and add the questions it couldn't answer."],
           "prueba": "The technical proof is public: the engine, 145 development conversations and four control sets of 30 (each written before a fix; the published figures come from the latest one, run for the first time after it), signature checks for Meta and Twilio webhooks, and the earlier runs that failed.",
           "prueba_l": "See the PP17 case study", "prueba_r": "Code on GitHub",
           "calc_h": "Missed calls → revenue calculator", "calc_p": "Every starting value is a demo assumption, not market data. Replace each one with your own numbers; nothing is sent anywhere.",
           "presets": "Start from an example (assumptions)", "sup": "assumption",
           "f": {"contactos_semana": ("Calls and messages per week", "Count a normal week. Assumption until you replace it."),
                 "pct_perdidas": ("% you don't answer in time", "Calls that ring out or messages answered hours later. Assumption."),
                 "pct_responden": ("% who reply to the assistant", "Of those, how many write back after the text. Assumption."),
                 "pct_cierre": ("% that become a job", "Of the conversations, how many end in a paid job or sale. Assumption."),
                 "ticket": ("Average job value (US$)", "For real estate, your commission per sale. Assumption."),
                 "pct_margen": ("Gross margin %", "What's left after materials and labor. Assumption.")},
           "plan_l": "Plan", "out": {"perdidas": "Missed contacts a month", "conversaciones": "Conversations recovered", "trabajos": "Jobs a month (average)",
                                     "ingresos": "Revenue recovered a month", "ganancia": "Gross profit a month", "mensual": "Monthly fee",
                                     "neto": "Net a month after the fee", "montaje": "Setup paid back in", "equilibrio": "Jobs a month to cover the fee"},
           "txt": {"meses": "{m} months", "no_recupera": "Not with these numbers", "trabajos": "{t} jobs"},
           "aviso_conv": "With these numbers you'd go over the plan's included conversations: the extra is billed at cost.",
           "calc_nota": f"Month = {SEMANAS_MES} weeks. Results are an estimate from your assumptions, not a promise of income. Fractions are monthly averages (0.3 sales a month ≈ one every three months).",
           "precios_h": "Prices", "montaje": "setup", "mes": "/month", "precios_n": "Opening prices without reviews; Meta, Twilio and AI costs included up to the plan's conversations, then at cost. 50% of setup on signing.",
           "onb_h": "Onboarding: your glossary, FAQ and services", "onb_p": "The assistant only knows what you approve. In a 45-minute call we fill one file, a script checks it (no errors, no missing safety rules) and you sign off before it goes live.",
           "onb": [("Services and prices", "What you do and don't do, prices you're happy to give by chat, what's only quoted after a visit."),
                   ("Frequently asked questions", "Your customers' 15 most common questions, in their own words, with your answer."),
                   ("Regional glossary", "Dominican, Puerto Rican, Mexican or Cuban words your customers use, so “se está botando el agua” is treated as a leak.")],
           "glos_h": "Glossary excerpt from the template (fictional business)", "glos_cols": ("Word", "Meaning"),
           "onb_l": "Questionnaire", "onb_l2": "Business file template",
           "a2p_h": "Texting in the US: A2P 10DLC and TCPA consent", "legal": "Plain-language technical explanation, not legal advice. Check your provider's current documentation and, if in doubt, a lawyer.",
           "a2p": ["A2P 10DLC: before an app texts from a regular US number, your business registers a brand (who sends) and a campaign (why, how people opt in, opt out and get help) through the provider. Unregistered traffic pays extra carrier fees and is filtered more (Twilio).",
                   "Opt-out by any reasonable means, honored within 10 business days at most; a single confirmation text within 5 minutes is allowed (47 CFR § 64.1200). Our engine stops immediately and confirms once.",
                   "Sales calls to homes only between 8 a.m. and 9 p.m. local time (§ 64.1200(c)(1)). The assistant sends no sales messages; reminders also stay within that window.",
                   "Missed-call text-back: one message to the number that just called, naming your business, no marketing, with STOP. We don't claim that's lawful in every case: you review it with your lawyer before we switch it on. Florida has its own telephone solicitation law (FTSA)."],
           "rd_h": "Dominican Republic: Law 172-13 on personal data",
           "rd": ["Consent is the general rule (free, unequivocal, specific, informed); data from a commercial relationship is an exception. The first message says who is answering and what the data is for.",
                  "People can access their data (habeas data): the owner can export or delete a conversation.",
                  "International transfer needs express authorization or a contract: the notice says WhatsApp, Twilio and the AI provider process messages outside the DR.",
                  "Health: the assistant never collects medical history or symptoms and never gives medical advice."],
           "fuentes": "Sources", "docs_h": "Documents and templates",
           "faq_h": "Questions", "faq": [("Is it an AI or a script?", "The PP17 engine is deterministic: rules plus search in your file, so every answer can be explained and measured and costs nothing per message. A language model can be plugged in for tone without touching the safety rules."),
                                        ("Whose WhatsApp and Twilio accounts?", "Yours. Numbers, registrations and data stay in your name; if you leave, you keep everything and we delete our copy."),
                                        ("What if it doesn't know?", "It says so and offers a person. Unanswered questions go into the monthly report so you can add the answer."),
                                        ("Does it work with Jobber, Housecall Pro or ServiceTitan?", "Booking works today with Cal.com or Google Calendar. Integration with field-service software depends on each vendor's API; I check it for your account before quoting.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)"},
    "es": {"other": RUTAS["en"], "ol": "English", "title": "Recepcionista de WhatsApp + SMS en español e inglés para contratistas y clínicas en RD",
           "desc": "Responde la llamada perdida, contesta solo con su lista de precios, agenda y pasa las urgencias a una persona, en español e inglés. Para contratistas hispanos en EE. UU. y turismo dental e inmobiliario en República Dominicana. Desde US$600 + US$199/mes.",
           "skip": "Saltar al contenido", "tag": "N16 · Recepcionista omnicanal",
           "h1": "La llamada que no pudo contestar se convierte en una cita, en español o en inglés.",
           "hero": "Cuando su equipo está en un techo o un paciente escribe a medianoche desde Nueva York, el asistente responde por WhatsApp o SMS con sus precios y servicios, agenda la visita y pasa las urgencias a una persona. Nunca da consejo médico, legal ni financiero, y respeta el STOP.",
           "cta": "Haga sus números", "cta2": "Agenda 15 minutos",
           "fono_h": "Grabado del motor (demo de PP17)", "fono_canal": "SMS", "fono_cita": "fuente",
           "stats_h": f"Medido en {C['conversaciones']} conversaciones de control nunca usadas para ajustar (PP17)",
           "stats": [("respuestas_correctas_con_cita_pct", "respuestas correctas con cita"), ("escalados_cuando_corresponde_pct", "escalados cuando corresponde"), ("consejos_prohibidos_dados", "consejos prohibidos dados")],
           "para_h": "Para quién es", "para": [("Contratistas hispanos en EE. UU.", "Aire acondicionado, plomería, techos, electricidad o control de plagas, con 2 a 15 técnicos en Florida, Texas, Arizona o California. SMS a la llamada perdida y urgencias al técnico de guardia."),
                                               ("Turismo dental y médico en RD", "Clínicas que atienden a la diáspora y a extranjeros: precios orientativos, días de estancia, traslado desde el aeropuerto y cita según la fecha de llegada. Nunca consejo médico."),
                                               ("Inmobiliarias para la diáspora (RD/LatAm)", "Consultas desde Nueva York o Madrid a las 11 de la noche: zonas, rangos de precio, requisitos y recorrido agendado, en persona o por video.")],
           "no_para": "No es para salones de belleza, barberías ni talleres pequeños (regatean y cancelan), ni para clínicas médicas de EE. UU. (HIPAA queda fuera de alcance).",
           "como_h": "Cómo funciona", "como": ["Una llamada no se contesta: quien llamó recibe un solo mensaje que nombra a su empresa y dice cómo darse de baja.",
                                               "El cliente escribe en español, inglés o spanglish. El asistente responde solo con su archivo aprobado y cita la sección internamente.",
                                               "Agenda la visita en su calendario y envía un recordatorio el día antes.",
                                               "Gas, humo, una fuga de agua, un bebé sin aire, un diente partido o «quiero una persona»: pasa el caso a su persona de guardia al momento.",
                                               "Cada mes repito sus conversaciones de prueba y añado las preguntas que no supo responder."],
           "prueba": "La prueba técnica es pública: el motor, 145 conversaciones de desarrollo y cuatro sets de control de 30 (cada uno escrito antes de un arreglo; las cifras publicadas son las del último, ejecutado por primera vez después), la verificación de firmas de los webhooks de Meta y Twilio, y las corridas anteriores que fallaron.",
           "prueba_l": "Ver el caso PP17", "prueba_r": "Código en GitHub",
           "calc_h": "Calculadora: llamadas perdidas → ingresos", "calc_p": "Cada valor inicial es un supuesto de demostración, no un dato de mercado. Cámbielos todos por sus números; no se envía nada a ningún sitio.",
           "presets": "Empezar desde un ejemplo (supuestos)", "sup": "supuesto",
           "f": {"contactos_semana": ("Llamadas y mensajes por semana", "Cuente una semana normal. Supuesto hasta que ponga el suyo."),
                 "pct_perdidas": ("% que no contesta a tiempo", "Llamadas que nadie toma o mensajes que se responden horas después. Supuesto."),
                 "pct_responden": ("% que responde al asistente", "De esos, cuántos escriben de vuelta tras el mensaje. Supuesto."),
                 "pct_cierre": ("% que se convierte en trabajo", "De las conversaciones, cuántas acaban en un trabajo o venta pagada. Supuesto."),
                 "ticket": ("Valor medio del trabajo (US$)", "En inmobiliaria, su comisión por venta. Supuesto."),
                 "pct_margen": ("Margen bruto %", "Lo que queda después de materiales y mano de obra. Supuesto.")},
           "plan_l": "Plan", "out": {"perdidas": "Contactos perdidos al mes", "conversaciones": "Conversaciones recuperadas", "trabajos": "Trabajos al mes (promedio)",
                                     "ingresos": "Ingresos recuperados al mes", "ganancia": "Ganancia bruta al mes", "mensual": "Mensualidad",
                                     "neto": "Neto al mes tras la mensualidad", "montaje": "El montaje se paga en", "equilibrio": "Trabajos al mes para cubrir la mensualidad"},
           "txt": {"meses": "{m} meses", "no_recupera": "No con estos números", "trabajos": "{t} trabajos"},
           "aviso_conv": "Con estos números superaría las conversaciones incluidas en el plan: el exceso se factura al costo.",
           "calc_nota": f"Mes = {SEMANAS_MES:g} semanas. El resultado es una estimación a partir de sus supuestos, no una promesa de ingresos. Las fracciones son promedios mensuales (0,3 ventas al mes ≈ una cada tres meses).".replace("4.33", "4,33"),
           "precios_h": "Precios", "montaje": "montaje", "mes": "/mes", "precios_n": "Precios de apertura sin reseñas; costos de Meta, Twilio e IA incluidos hasta las conversaciones del plan, después al costo. 50 % del montaje al firmar.",
           "onb_h": "Onboarding: su glosario, sus preguntas frecuentes y sus servicios", "onb_p": "El asistente solo sabe lo que usted aprueba. En una llamada de 45 minutos llenamos un archivo, un script lo revisa (sin errores ni reglas de seguridad faltantes) y usted lo aprueba antes de encenderlo.",
           "onb": [("Servicios y precios", "Lo que hace y lo que no, los precios que acepta dar por chat y lo que solo se cotiza tras la visita."),
                   ("Preguntas frecuentes", "Las 15 preguntas más comunes de sus clientes, con sus palabras, y la respuesta que usted da."),
                   ("Glosario regional", "Palabras dominicanas, puertorriqueñas, mexicanas o cubanas de sus clientes, para que «se está botando el agua» se trate como una fuga.")],
           "glos_h": "Extracto del glosario de la plantilla (negocio inventado)", "glos_cols": ("Palabra", "Significado"),
           "onb_l": "Cuestionario", "onb_l2": "Plantilla del archivo del negocio",
           "a2p_h": "SMS en EE. UU.: registro A2P 10DLC y consentimiento (TCPA)", "legal": "Explicación técnica en lenguaje llano, no asesoría legal. Verifique la documentación vigente de su proveedor y, si hay dudas, consulte a un abogado.",
           "a2p": ["A2P 10DLC: antes de que una aplicación envíe SMS desde un número normal de EE. UU., su empresa registra una marca (quién envía) y una campaña (para qué, cómo se da el consentimiento, la baja y la ayuda) a través del proveedor. El tráfico sin registrar paga cargos extra de los operadores y se filtra más (Twilio).",
                  "Baja por cualquier medio razonable, respetada como máximo en 10 días hábiles; se permite un único texto de confirmación en 5 minutos (47 CFR § 64.1200). Nuestro motor para al instante y confirma una vez.",
                  "Llamadas de venta a hogares solo entre las 8:00 y las 21:00 hora local (§ 64.1200(c)(1)). El asistente no envía ventas; los recordatorios también respetan esa franja.",
                  "SMS a la llamada perdida: un mensaje al número que acaba de llamar, con el nombre de su empresa, sin publicidad y con STOP. No afirmamos que sea legal en todos los casos: lo revisa con su abogado antes de activarlo. Florida tiene su propia ley de llamadas de venta (FTSA)."],
           "rd_h": "República Dominicana: Ley 172-13 de datos personales",
           "rd": ["El consentimiento es la regla general (libre, inequívoco, específico e informado); los datos de una relación comercial son una excepción. El primer mensaje dice quién responde y para qué se usan los datos.",
                  "La persona puede acceder a sus datos (habeas data): el dueño puede exportar o borrar una conversación.",
                  "La transferencia internacional exige autorización expresa o un contrato: el aviso dice que WhatsApp, Twilio y el proveedor de IA procesan los mensajes fuera de RD.",
                  "Salud: el asistente nunca recoge historia clínica ni síntomas y nunca da consejo médico."],
           "fuentes": "Fuentes", "docs_h": "Documentos y plantillas",
           "faq_h": "Preguntas", "faq": [("¿Es una IA o un guion?", "El motor de PP17 es determinista: reglas más búsqueda en su archivo, así que cada respuesta se puede explicar y medir, y no cuesta nada por mensaje. Se puede añadir un modelo de lenguaje para el tono sin tocar las reglas de seguridad."),
                                         ("¿De quién son las cuentas de WhatsApp y Twilio?", "Suyas. Números, registros y datos quedan a su nombre; si se va, se lo queda todo y borramos nuestra copia."),
                                         ("¿Y si no sabe la respuesta?", "Lo dice y ofrece una persona. Las preguntas sin respuesta van al informe mensual para que añada la respuesta."),
                                         ("¿Funciona con Jobber, Housecall Pro o ServiceTitan?", "Hoy agenda con Cal.com o Google Calendar. La integración con software de servicio de campo depende de la API de cada uno; la compruebo para su cuenta antes de cotizar.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)"},
}
FUENTES = [("Twilio · A2P 10DLC", "https://www.twilio.com/docs/messaging/compliance/a2p-10dlc"),
           ("47 CFR § 64.1200 (Cornell LII)", "https://www.law.cornell.edu/cfr/text/47/64.1200"),
           ("Florida Statutes § 501.059", "http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.059.html")]
FUENTES_RD = [("DLA Piper · Dominican Republic", "https://www.dlapiperdataprotection.com/index.html?t=law&c=DO")]


def head(lang, t):
    path = RUTAS[lang]
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}"><link rel="canonical" href="{URL}{path}">
<link rel="alternate" hreflang="en" href="{URL}{RUTAS["en"]}"><link rel="alternate" hreflang="es" href="{URL}{RUTAS["es"]}">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#10231b"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def burbujas(lang, t) -> str:
    """Conversación real del motor de PP17: ES = SMS de llamada perdida + reserva HVAC; EN = reserva dental por WhatsApp."""
    if lang == "es":
        neg, conv = D["hvac"]["nombre"], D["hvac"]["conversacion"]
        items = ['<li class="evento"><span aria-hidden="true">☎ </span>Llamada perdida · el sistema envía un solo SMS</li>', f'<li class="bot">{E(D["hvac"]["llamada_perdida"])}</li>']
    else:
        neg, conv = D["dental"]["nombre"], D["dental"]["conversacion"]
        items = []
    for turno in conv:
        items.append(f'<li class="cli">{E(turno["cliente"])}</li>')
        for a in turno["asistente"]:
            cita = f'<span class="cita">{t["fono_cita"]}: {E(turno["cita"])}</span>' if turno.get("cita") else ""
            items.append(f'<li class="bot{" ok" if turno["accion"] == "reserva" else ""}">{E(a)}{cita}</li>')
    canal = "SMS" if lang == "es" else "WhatsApp"
    return (f'<figure class="fono" aria-label="{E(t["fono_h"])}"><figcaption><span class="canal">{canal}</span> {E(neg)}</figcaption>'
            f'<ol class="hilo">{"".join(items)}</ol><p class="fono-pie">{E(t["fono_h"])}</p></figure>')


def stats(lang, t) -> str:
    es = lang == "es"
    out = []
    for k, lab in t["stats"]:
        v = C[k]
        val = pct(v, es) if k.endswith("_pct") else str(v)
        out.append(f'<div><dt>{E(lab)}</dt><dd>{val}</dd></div>')
    return f'<div class="stats"><p class="stats-h">{E(t["stats_h"])}</p><dl>{"".join(out)}</dl></div>'


def calculadora(lang, t) -> str:
    es = lang == "es"
    ini = SUPUESTOS["contratista"]
    presets = "".join(f'<button type="button" class="preset" data-preset="{k}" aria-pressed="{"true" if k == "contratista" else "false"}">{E(s["nombre"][lang])}</button>' for k, s in SUPUESTOS.items())
    campos = []
    for k in CAMPOS:
        lab, nota = t["f"][k]
        lo, hi = LIMITES[k]
        paso = "10" if k == "ticket" else "1"
        campos.append(f'<div class="campo"><label for="f-{k}">{E(lab)} <span class="sup">{t["sup"]}</span></label>'
                      f'<input id="f-{k}" name="{k}" type="number" min="{lo}" max="{hi}" step="{paso}" value="{ini[k]}" inputmode="decimal" aria-describedby="n-{k}">'
                      f'<p class="nota-campo" id="n-{k}">{E(nota)}</p></div>')
    opciones = "".join(f'<option value="{k}"{" selected" if k == "completo" else ""}>{E(p["nombre"][lang])} · US${p["mensual"]}{t["mes"]}</option>' for k, p in PLANES.items())
    campos.append(f'<div class="campo"><label for="f-plan">{t["plan_l"]}</label><select id="f-plan" name="plan">{opciones}</select></div>')
    salida = "".join(f'<div{" class=\"grande\"" if k in ("ingresos", "neto") else ""}><dt>{E(v)}</dt><dd id="o-{k}">—</dd></div>' for k, v in t["out"].items())
    datos = {"SUPUESTOS": {k: {c: s[c] for c in CAMPOS} for k, s in SUPUESTOS.items()}, "CAMPOS": list(CAMPOS), "LIMITES": LIMITES,
             "PLANES": {k: {x: p[x] for x in ("montaje", "mensual", "conversaciones")} for k, p in PLANES.items()}, "SEMANAS_MES": SEMANAS_MES, "textos": t["txt"]}
    return f"""<section id="calc-s" aria-labelledby="h-calc"><h2 id="h-calc">{t["calc_h"]}</h2><p class="lead">{E(t["calc_p"])}</p>
<div class="presets" role="group" aria-label="{E(t["presets"])}"><span class="presets-l">{E(t["presets"])}:</span>{presets}</div>
<div class="calc"><form id="calc" class="form-calc">{"".join(campos)}</form>
<div class="calc-out"><dl aria-live="polite">{salida}</dl><p id="o-aviso" class="aviso-conv" hidden>{E(t["aviso_conv"])}</p></div></div>
<p class="nota">{E(t["calc_nota"])}</p>
<script type="application/json" id="datos-calc">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>"""


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    fmt = (lambda n: f"{n:,}".replace(",", ".")) if es else (lambda n: f"{n:,}")
    planes = "".join(f'<div class="plan"><h3>{E(p["nombre"][lang])}</h3><p class="precio"><b>US${fmt(p["montaje"])}</b> {t["montaje"]} + <b>US${p["mensual"]}</b>{t["mes"]}</p>'
                     f'<ul>{"".join(f"<li>{E(x)}</li>" for x in p["incluye"][lang])}</ul></div>' for p in PLANES.values())
    glos = yaml.safe_load((ROOT / "negocio" / "plantillas" / "NEGOCIO-PLANTILLA.yaml").read_text(encoding="utf-8"))["glosario"]
    filas = "".join(f'<tr><th scope="row" lang="es">{E(g["termino"])}</th><td lang="es">{E(g["significa"])}</td></tr>' for g in glos)
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    fu = lambda lst: " · ".join(f'<a href="{E(u)}">{E(n)}</a>' for n, u in lst)
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": ["US", "DO"],
          "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL},
          "offers": [{"@type": "Offer", "name": p["nombre"][lang], "price": p["montaje"], "priceCurrency": "USD"} for p in PLANES.values()]}
    p17 = PP17 + ("/es/" if es else "/")
    return head(lang, t) + f"""<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><div class="hero-txt"><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p>
<p class="acciones"><a class="cta" href="#calc-s">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p>{stats(lang, t)}</div>
{burbujas(lang, t)}</div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-para"><h2 id="h-para">{t["para_h"]}</h2><div class="tarjetas">{"".join(f"<div class=\"tarjeta\"><h3>{E(a)}</h3><p>{E(b)}</p></div>" for a, b in t["para"])}</div>
<p class="no-para">{E(t["no_para"])}</p></section>
<section aria-labelledby="h-como"><h2 id="h-como">{t["como_h"]}</h2><ol class="pasos">{"".join(f"<li>{E(x)}</li>" for x in t["como"])}</ol>
<p class="aviso">{E(t["prueba"])} <a href="{p17}">{t["prueba_l"]}</a> · <a href="{PP17_REPO}">{t["prueba_r"]}</a></p></section>
{calculadora(lang, t)}
<section aria-labelledby="h-precios"><h2 id="h-precios">{t["precios_h"]}</h2><div class="planes">{planes}</div><p class="nota">{E(t["precios_n"])}</p></section>
<section aria-labelledby="h-onb"><h2 id="h-onb">{t["onb_h"]}</h2><p class="lead">{E(t["onb_p"])}</p>
<div class="tarjetas">{"".join(f"<div class=\"tarjeta\"><h3>{E(a)}</h3><p>{E(b)}</p></div>" for a, b in t["onb"])}</div>
<div class="tabla"><table><caption>{E(t["glos_h"])}</caption><thead><tr><th scope="col">{t["glos_cols"][0]}</th><th scope="col">{t["glos_cols"][1]}</th></tr></thead><tbody>{filas}</tbody></table></div>
<p><a href="/docs/CUESTIONARIO-ONBOARDING.md">{t["onb_l"]}</a> · <a href="/docs/plantillas/NEGOCIO-PLANTILLA.yaml">{t["onb_l2"]}</a></p></section>
<section aria-labelledby="h-a2p"><h2 id="h-a2p">{t["a2p_h"]}</h2><p class="legal">{E(t["legal"])}</p><ul class="puntos">{"".join(f"<li>{E(x)}</li>" for x in t["a2p"])}</ul>
<p class="fuentes">{t["fuentes"]}: {fu(FUENTES)}</p></section>
<section aria-labelledby="h-rd"><h2 id="h-rd">{t["rd_h"]}</h2><p class="legal">{E(t["legal"])}</p><ul class="puntos">{"".join(f"<li>{E(x)}</li>" for x in t["rd"])}</ul>
<p class="fuentes">{t["fuentes"]}: {fu(FUENTES_RD)}</p></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/calculadora.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/recepcionista-whatsapp-sms", "whatsapp-sms-receptionist", "docs/plantillas"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "calculadora.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    for lang, rutas in (("en", ("", RUTAS["en"].strip("/"))), ("es", ("es", RUTAS["es"].strip("/")))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in RUTAS.values()) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import creem  # enlaces de pago de Creem (negocio/creem-links.json)
    print("enlaces de Creem en", creem.inyectar(ROOT), "páginas")
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
