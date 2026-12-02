# DECISIONES · N16

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | **La lista auditada reemplaza el N16 original** (agente de voz bilingüe para clínicas y servicios del hogar) por un recepcionista **WhatsApp + SMS** para contratistas hispanos de EE. UU. y turismo médico/inmobiliario en RD/LatAm. | `LISTA-40-AUDITADA.md`: HIPAA y voz commodity en el original; Argon propuso el giro y se aceptó con el requisito A2P 10DLC/TCPA. Del original se conservan: calculadora de ROI (llamadas perdidas × ticket), escalado humano obligatorio, prospección sin llamadas automatizadas, KPI de 90 días → 1 piloto pagado, y «solo vale con integración y QA». |
| 2026-12-02 | Fuera: salones, barberías, talleres pequeños y clínicas médicas de EE. UU. | Lista auditada (regatean y cancelan) y prompt N16 original (HIPAA). |
| 2026-12-02 | Precios: Esencial US$600 + US$199/mes (300 conversaciones), Completo US$1.200 + US$299/mes (600). Montaje 50/50. **[inferencia]** | Los extremos del rango de la lista auditada (US$600–1.200 + US$199–299/mes). El reparto en dos planes, los topes de conversaciones y el 50/50 son propuesta mía: **Jeremy debe aprobarlo.** |
| 2026-12-02 | Los valores iniciales de la calculadora (contactos, % perdidos, % que responde, % de cierre, ticket, margen) son **supuestos de demostración**, no datos de mercado; cada campo lo dice. | El brief prohíbe inventar cifras de mercado. La cifra del prompt original («~80 % de ingresos por teléfono», firstminute) no tiene URL abierta, así que no se usa. |
| 2026-12-02 | Redondeo «mitad hacia arriba» (`floor(x·10+0,5)/10`) en Python y JS. | `round()` de Python redondea al par y `Math.round` no: con la misma fórmula ambos dan exactamente lo mismo (el test lo compara en 13 casos, incluidos valores raros). |
| 2026-12-02 | Hallmark: una conversación **real grabada del motor de PP17** (ES: SMS de llamada perdida + reserva HVAC; EN: reserva dental por WhatsApp) y las 3 cifras reales de su set de control. Instantánea en `datos/pp17.json`; un test exige que coincida con PP17. | Datos reales del proyecto en la cabecera, sin tocar PP17. |
| 2026-12-02 | Onboarding como archivo YAML en el formato del motor de PP17 + `glosario`, `escalado`, `consentimiento` y `faq_pendientes`, con validador. | Que lo que se recoge en la llamada se pueda cargar tal cual y se compruebe (STOP en el primer mensaje, 911 en seguridad, regex válidas, «\b» mal escrito en YAML, fallo real de PP17). |
| 2026-12-02 | A2P 10DLC y TCPA explicados solo con lo comprobado en fuentes abiertas: Twilio (marca + campaña, cargos y filtrado sin registro, Sole Proprietor), 47 CFR § 64.1200 en Cornell LII (baja por medio razonable ≤10 días hábiles, confirmación en 5 min, 8:00–21:00), Florida § 501.059 (definición de consentimiento escrito). | La página de la FCC y la del Federal Register bloquearon el acceso automático; se usó el texto del reglamento en Cornell. No se cita ninguna fecha de bloqueo de tráfico no registrado porque la página de Twilio abierta no la daba. |
| 2026-12-02 | El SMS de llamada perdida se presenta como la opción **más conservadora**, sin afirmar que sea legal en todos los casos; el cliente lo revisa con su abogado antes de activarlo. | Que alguien llame no equivale automáticamente a consentimiento escrito; no damos asesoría legal. |
| 2026-12-02 | Ley 172-13 resumida desde DLA Piper (consentimiento, acceso/habeas data, seguridad, transferencia internacional, sin autoridad dedicada ni notificación obligatoria). Plazos internos de 10 días hábiles para solicitudes y 72 h para incidentes: **[inferencia]**, propuesta nuestra, no plazo legal. | No se abrió el texto oficial (enlace de la Consultoría Jurídica caído); se cita la fuente secundaria. |
| 2026-12-02 | Calculadora sin backend; CSP estricta de n08 + `Content-Type: text/plain; charset=utf-8` para `/docs/*` (los .md y el .yaml se ven en el navegador con tildes). | Sin envío de datos; `form-action 'none'`. |
| 2026-12-02 | Fuentes: Familjen Grotesk 700, Mulish 400/700, Spline Sans Mono 400 (Fontsource 5.3.0 vía jsDelivr, OFL-1.1). | No usadas en los otros proyectos. |
| 2026-12-02 | `.venv` propio con `uv`: playwright, axe-playwright-python (MPL-2.0) y PyYAML (MIT) de PyPI. | El venv de n02 no tiene PyYAML y no se modifica el de otro proyecto. |

## 2026-12-02 · Precios aprobados y Creem

- **Precios aprobados por delegación**: Jeremy delegó la aprobación en el chat el 2026-12-02 («sé tú el juez»). Se aprueban los precios ya publicados; se revisan tras el primer cliente real con horas medidas.
- Productos creados en Creem (merchant of record, tienda Jeiperd, modo live, categoría fiscal «Digital goods or service»). Solo productos de precio fijo; lo que es «desde» o a medida sigue por presupuesto.
- Los productos «50% deposit» se cobran dos veces: al firmar y al entregar (el mismo enlace sirve para ambos pagos).
- La página muestra una sección «Contratar / Buy» generada por `scripts/creem.py` a partir de `negocio/creem-links.json`.

| Producto | Precio | Enlace de pago |
|---|---|---|
| WhatsApp + SMS receptionist · Essential setup · 50% deposit | US$300 | https://www.creem.io/payment/prod_7El6KxByhjQDJVsqvFl6rz |
| WhatsApp + SMS receptionist · Complete setup · 50% deposit | US$600 | https://www.creem.io/payment/prod_41aaurTKqS3TxToE3nGW6A |
| WhatsApp + SMS receptionist · Essential monthly | US$199/mes | https://www.creem.io/payment/prod_4sAGvtivXAepF6It924LmL |
| WhatsApp + SMS receptionist · Complete monthly | US$299/mes | https://www.creem.io/payment/prod_3Irc6V2qlXGF9KMuTRjDoM |

