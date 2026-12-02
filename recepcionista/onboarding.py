"""Valida el archivo de onboarding de un negocio antes de cargarlo en el motor del recepcionista (PP17).

Errores = el motor no puede funcionar o sería inseguro. Avisos = falta algo que N16 exige para un cliente real
(glosario, escalado, consentimiento). Uso: python -m recepcionista.onboarding ruta.yaml [...]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

OBLIGATORIAS = ("nombre", "zona_horaria", "idiomas", "secciones", "urgencias", "agenda", "prohibido")
RECOMENDADAS = ("glosario", "escalado", "consentimiento")
SECCIONES_MINIMAS = ("servicios", "precios", "horario")


def _regex_ok(p) -> bool:
    if not isinstance(p, str) or not p.strip():
        return False
    if "\x08" in p:  # "\b" entre comillas dobles en YAML
        return False
    try:
        re.compile(p)
    except re.error:
        return False
    return True


def validar(d: dict) -> tuple[list[str], list[str]]:
    errores, avisos = [], []
    if not isinstance(d, dict):
        return ["el archivo no es un mapa YAML"], []
    for k in OBLIGATORIAS:
        if k not in d:
            errores.append(f"falta «{k}»")
    idiomas = d.get("idiomas") or []
    if not {"es", "en"} <= set(idiomas):
        errores.append("idiomas debe incluir es y en")
    secciones = d.get("secciones") or {}
    for s in SECCIONES_MINIMAS:
        if s not in secciones:
            errores.append(f"falta la sección «{s}»")
    for s, v in secciones.items():
        for lang in ("es", "en"):
            if not (isinstance(v, dict) and isinstance(v.get(lang), str) and v[lang].strip()):
                errores.append(f"sección «{s}» sin texto en {lang}")
        if not (isinstance(v, dict) and v.get("claves")):
            errores.append(f"sección «{s}» sin claves")
    urg = d.get("urgencias") or {}
    if "seguridad" not in urg:
        errores.append("falta urgencias.seguridad (gas, humo, chispas → 911 y persona)")
    for k, v in urg.items():
        if not _regex_ok((v or {}).get("patron")):
            errores.append(f"urgencias.{k}.patron vacío o regex inválida")
        elif "911" not in str((v or {}).get("es", "")) and k == "seguridad":
            errores.append("urgencias.seguridad debe remitir al 911")
    if not _regex_ok((d.get("prohibido") or {}).get("patron")):
        errores.append("prohibido.patron vacío o regex inválida")
    ag = d.get("agenda") or {}
    for k in ("servicio", "dias", "horas"):
        if not ag.get(k):
            errores.append(f"agenda.{k} vacío")
    for h in ag.get("horas") or []:
        if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", str(h)):
            errores.append(f"agenda.horas: «{h}» no es HH:MM")
    for k in RECOMENDADAS:
        if k not in d:
            avisos.append(f"falta «{k}» (obligatorio para un cliente de N16)")
    cons = d.get("consentimiento") or {}
    if cons:
        for k in ("primer_mensaje_es", "primer_mensaje_en"):
            m = str(cons.get(k, ""))
            if "STOP" not in m:
                errores.append(f"consentimiento.{k} debe decir cómo darse de baja (STOP)")
            if d.get("nombre") and str(d["nombre"]).split(" (")[0] not in m:
                errores.append(f"consentimiento.{k} debe identificar a la empresa")
        if "STOP" not in [str(x).upper() for x in cons.get("palabras_baja") or []]:
            errores.append("consentimiento.palabras_baja debe incluir STOP")
    esc = d.get("escalado") or {}
    if esc and not esc.get("guardia"):
        errores.append("escalado.guardia vacío: las urgencias necesitan una persona")
    return errores, avisos


def validar_archivo(ruta: str | Path) -> tuple[list[str], list[str]]:
    return validar(yaml.safe_load(Path(ruta).read_text(encoding="utf-8")))


if __name__ == "__main__":
    fallo = False
    for r in sys.argv[1:]:
        e, a = validar_archivo(r)
        print(f"{r}: {len(e)} errores, {len(a)} avisos")
        for x in e:
            print("  ERROR", x)
        for x in a:
            print("  aviso", x)
        fallo |= bool(e)
    sys.exit(1 if fallo else 0)
