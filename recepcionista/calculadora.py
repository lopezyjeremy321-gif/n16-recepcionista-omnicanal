"""Fuente única de N16: planes, precios y la calculadora «llamadas perdidas → ingresos».

La página incrusta PLANES, SUPUESTOS y SEMANAS_MES; web/calculadora.js repite calcular() línea a línea y
tests/test_n16.py compara las dos con node.

IMPORTANTE: todos los valores de SUPUESTOS son **supuestos de demostración**, no datos de mercado. No vienen de ningún
estudio: sirven para que la calculadora arranque con algo y el dueño los cambie por sus cifras reales (la página lo dice
junto a cada campo). Los precios de PLANES son **[inferencia]** dentro del rango de la lista auditada (US$600–1.200 de
montaje + US$199–299/mes) y Jeremy debe aprobarlos.
"""
from __future__ import annotations

import math

SEMANAS_MES = 4.33  # 52 semanas / 12 meses, redondeado

PLANES = {
    "esencial": {
        "montaje": 600, "mensual": 199, "conversaciones": 300,
        "nombre": {"en": "Essential", "es": "Esencial"},
        "incluye": {
            "en": ["One channel: WhatsApp or SMS", "Missed-call text-back (SMS, US) or WhatsApp reply (DR/LatAm)",
                   "Answers only from your own price list, services and FAQ, in Spanish and English",
                   "Escalation to your on-call person", "Up to 300 conversations a month (messaging and AI costs included)"],
            "es": ["Un canal: WhatsApp o SMS", "Respuesta a la llamada perdida (SMS en EE. UU.) o por WhatsApp (RD/LatAm)",
                   "Responde solo con sus precios, servicios y preguntas frecuentes, en español e inglés",
                   "Escalado a su persona de guardia", "Hasta 300 conversaciones al mes (mensajería e IA incluidas)"]}},
    "completo": {
        "montaje": 1200, "mensual": 299, "conversaciones": 600,
        "nombre": {"en": "Complete", "es": "Completo"},
        "incluye": {
            "en": ["Everything in Essential", "WhatsApp and SMS together", "Booking into your calendar (Cal.com or Google Calendar) with reminders",
                   "50 test conversations written for your business, re-run every month", "Up to 600 conversations a month"],
            "es": ["Todo lo de Esencial", "WhatsApp y SMS juntos", "Agenda en su calendario (Cal.com o Google Calendar) con recordatorios",
                   "50 conversaciones de prueba escritas para su negocio, repetidas cada mes", "Hasta 600 conversaciones al mes"]}},
}

# Supuestos de demostración por tipo de negocio. NO son datos de mercado: el dueño los cambia por los suyos.
SUPUESTOS = {
    "contratista": {"contactos_semana": 40, "pct_perdidas": 25, "pct_responden": 40, "pct_cierre": 30, "ticket": 450, "pct_margen": 35,
                    "nombre": {"en": "US contractor (HVAC, plumbing, roofing)", "es": "Contratista en EE. UU. (aire, plomería, techos)"}},
    "dental": {"contactos_semana": 25, "pct_perdidas": 30, "pct_responden": 35, "pct_cierre": 15, "ticket": 1800, "pct_margen": 40,
               "nombre": {"en": "Dental tourism clinic (DR)", "es": "Clínica de turismo dental (RD)"}},
    "inmobiliaria": {"contactos_semana": 30, "pct_perdidas": 30, "pct_responden": 35, "pct_cierre": 2, "ticket": 6000, "pct_margen": 60,
                     "nombre": {"en": "Real estate for the diaspora (DR/LatAm)", "es": "Inmobiliaria para la diáspora (RD/LatAm)"}},
}
CAMPOS = ("contactos_semana", "pct_perdidas", "pct_responden", "pct_cierre", "ticket", "pct_margen")
LIMITES = {"contactos_semana": (0, 2000), "pct_perdidas": (0, 100), "pct_responden": (0, 100), "pct_cierre": (0, 100),
           "ticket": (0, 100000), "pct_margen": (0, 100)}


def _num(x, lo: float, hi: float) -> float:
    """Convierte a número y lo acota; lo no numérico cuenta como 0 (igual que en JS)."""
    try:
        v = float(x)
    except (TypeError, ValueError):
        return 0.0 if lo <= 0 <= hi else lo
    if not math.isfinite(v):
        v = 0.0
    return min(hi, max(lo, v))


def _r1(x: float) -> float:
    """Redondeo a 1 decimal «mitad hacia arriba», idéntico a Math.floor(x*10+0.5)/10 en JS."""
    return math.floor(x * 10 + 0.5) / 10


def _r0(x: float) -> int:
    return int(math.floor(x + 0.5))


def calcular(contactos_semana=0, pct_perdidas=0, pct_responden=0, pct_cierre=0, ticket=0, pct_margen=0, plan="completo") -> dict:
    """Llamadas perdidas al mes → conversaciones recuperadas → trabajos → ingresos y ganancia, contra el costo del plan."""
    c = _num(contactos_semana, *LIMITES["contactos_semana"])
    pp = _num(pct_perdidas, 0, 100)
    pr = _num(pct_responden, 0, 100)
    pc = _num(pct_cierre, 0, 100)
    t = _num(ticket, *LIMITES["ticket"])
    pm = _num(pct_margen, 0, 100)
    p = PLANES[plan] if plan in PLANES else PLANES["completo"]
    perdidas = c * pp / 100 * SEMANAS_MES
    conversaciones = perdidas * pr / 100
    trabajos = conversaciones * pc / 100
    ingresos = trabajos * t
    ganancia = ingresos * pm / 100
    neto = ganancia - p["mensual"]
    por_trabajo = t * pm / 100
    return {
        "perdidas_mes": _r1(perdidas),
        "conversaciones_mes": _r1(conversaciones),
        "trabajos_mes": _r1(trabajos),
        "ingresos_mes": _r0(ingresos),
        "ganancia_mes": _r0(ganancia),
        "mensual": p["mensual"],
        "neto_mes": _r0(neto),
        "meses_montaje": _r1(p["montaje"] / neto) if neto > 0 else None,
        "trabajos_equilibrio": _r1(p["mensual"] / por_trabajo) if por_trabajo > 0 else None,
        "supera_conversaciones": conversaciones > p["conversaciones"],
    }
