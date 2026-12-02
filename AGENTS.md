# AGENTS.md · N16 Recepcionista omnicanal (WhatsApp + SMS)

Negocio sobre la prueba técnica PP17 (`../pp17-recepcionista-omnicanal`, en vivo en https://pp17-recepcionista-omnicanal.vercel.app). **N16 no modifica PP17**: solo lee sus `verificacion/*.json` y sus archivos de negocio.

| Qué | Dónde / comando (siempre `.venv/Scripts/python.exe`, con `PLAYWRIGHT_BROWSERS_PATH=D:/ClaudeBrain/cache/ms-playwright`) |
|---|---|
| Planes, precios, supuestos y calculadora (fuente única) | `recepcionista/calculadora.py`; `web/calculadora.js` repite `calcular()` y los tests comparan con `node` |
| Validar el archivo de onboarding de un cliente | `python -m recepcionista.onboarding <archivo.yaml>` (0 errores y 0 avisos antes de encender) |
| Página EN `/whatsapp-sms-receptionist/` (y `/`), ES `/es/recepcionista-whatsapp-sms/` (y `/es/`) | `python scripts/build_site.py` → `site/` (refresca `datos/pp17.json` desde PP17) |
| Verificación (puerto 4680; rango de N16: 4680–4689) | `python scripts/verify_site.py` → `verificacion/resultados.json`, capturas en `docs/capturas/`, `web/og.png`; después vuelva a ejecutar `build_site.py` para copiar el og |
| Pruebas | `python -X utf8 -m unittest discover -s tests -t .` |
| Negocio | `negocio/` (contrato, A2P 10DLC/TCPA, Ley 172-13, onboarding, prospección, CRM, textos, Creem) |
| Desplegar | `git push` a `main` (Vercel `n16-recepcionista-omnicanal`, Root Directory `site`) |

## Reglas
- **Nunca enviar mensajes reales** (SMS, WhatsApp, correo) ni llamar a un negocio «para probar». La prospección es borrador hasta que Jeremy apruebe cada envío.
- Nada de SMS/WhatsApp en frío ni listas compradas. STOP se respeta siempre.
- Los valores de `SUPUESTOS` son **supuestos de demostración**: no presentarlos nunca como datos de mercado. Los precios de `PLANES` son **[inferencia]** pendientes de Jeremy.
- No es asesoría legal: A2P 10DLC, TCPA y Ley 172-13 se explican y se remiten al proveedor y a un abogado. No prometer cumplimiento.
- No vender a salones, barberías ni talleres pequeños, ni a clínicas médicas de EE. UU.
