# N16 · Recepcionista omnicanal (WhatsApp + SMS) en español e inglés

Servicio para **contratistas hispanos en EE. UU.** (aire, plomería, techos) y **turismo dental/médico e inmobiliario en República Dominicana y LatAm**: cuando no pueden contestar, el asistente responde por SMS o WhatsApp **solo con la información aprobada del negocio**, agenda la visita y **pasa las urgencias a una persona**. Nunca da consejo médico, legal ni financiero.

Página: https://n16-recepcionista-omnicanal.vercel.app/es/recepcionista-whatsapp-sms/ · Inglés: https://n16-recepcionista-omnicanal.vercel.app/whatsapp-sms-receptionist/ · [English README](README.en.md)

Prueba técnica (no modificada por este repo): **PP17** https://pp17-recepcionista-omnicanal.vercel.app — en 30 conversaciones de control nunca usadas para ajustar: **92,9 %** de respuestas correctas con cita, **100 %** de escalados cuando corresponde, **0** consejos prohibidos.

![Página en modo claro](docs/capturas/pagina-claro.png)

## Qué hay aquí
- **Calculadora de llamadas perdidas → ingresos** en la página (`recepcionista/calculadora.py` = `web/calculadora.js`, comparadas con `node` en los tests). **Todos los valores iniciales son supuestos de demostración** marcados como tales junto a cada campo; el dueño los cambia por los suyos.
- **Onboarding del negocio**: [cuestionario](negocio/CUESTIONARIO-ONBOARDING.md) (servicios, FAQ, glosario regional, urgencias, consentimiento) y [plantilla YAML](negocio/plantillas/NEGOCIO-PLANTILLA.yaml) en el formato del motor de PP17, validada por `recepcionista/onboarding.py`.
- **SMS en EE. UU.**: [A2P 10DLC y consentimiento TCPA explicados](negocio/A2P-10DLC-TCPA.md), con fuentes (Twilio, 47 CFR § 64.1200, Florida § 501.059). **No es asesoría legal.**
- **RD**: [Ley 172-13 de datos personales](negocio/LEY-172-13-DATOS.md) aplicada al recepcionista (fuente: DLA Piper).
- [Contrato](negocio/CONTRATO.md), [prospección en borrador](negocio/PROSPECCION.md), [CRM](negocio/CRM.csv), [textos para plataformas](negocio/TEXTOS-PLATAFORMAS.md), [productos de Creem](negocio/CREEM-PRODUCTOS.md).

## Precios [inferencia, pendientes de aprobación]
Esencial US$600 + US$199/mes (un canal, 300 conversaciones) · Completo US$1.200 + US$299/mes (WhatsApp + SMS, agenda, 600 conversaciones).

## Verificación (`verificacion/resultados.json`)
Calculadora en el navegador = Python en 4 casos (ejemplos y valores escritos a mano, ES y EN) · axe **0 violaciones** en EN/ES, claro/oscuro · móvil 390 px sin scroll horizontal · 0 errores de JS · 13 pruebas OK. **No se envió ningún mensaje real**: no hay cuentas de WhatsApp ni Twilio.

Comandos y reglas: [AGENTS.md](AGENTS.md) · [DECISIONES.md](DECISIONES.md) · [PENDIENTES.md](PENDIENTES.md)

## Licencia
Código MIT. Fuentes Familjen Grotesk, Mulish y Spline Sans Mono bajo SIL Open Font License 1.1.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
