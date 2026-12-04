---
title: "Recepcionista de WhatsApp y SMS para contratistas | Jeiperd"
description: "Responde llamadas perdidas con sus precios, agenda y pasa urgencias a una persona, en español e inglés. Desde US$600 + US$199/mes. Haga sus números."
url: "https://n16-recepcionista-omnicanal.vercel.app/es/recepcionista-whatsapp-sms/"
lang: "es"
updated: "2026-12-04"
---

## Para quién es

### Contratistas hispanos en EE. UU.

Aire acondicionado, plomería, techos, electricidad o control de plagas, con 2 a 15 técnicos en Florida, Texas, Arizona o California. SMS a la llamada perdida y urgencias al técnico de guardia.

### Turismo dental y médico en RD

Clínicas que atienden a la diáspora y a extranjeros: precios orientativos, días de estancia, traslado desde el aeropuerto y cita según la fecha de llegada. Nunca consejo médico.

### Inmobiliarias para la diáspora (RD/LatAm)

Consultas desde Nueva York o Madrid a las 11 de la noche: zonas, rangos de precio, requisitos y recorrido agendado, en persona o por video.

No es para salones de belleza, barberías ni talleres pequeños (regatean y cancelan), ni para clínicas médicas de EE. UU. (HIPAA queda fuera de alcance).

## Cómo funciona

- Una llamada no se contesta: quien llamó recibe un solo mensaje que nombra a su empresa y dice cómo darse de baja.
- El cliente escribe en español, inglés o spanglish. El asistente responde solo con su archivo aprobado y cita la sección internamente.
- Agenda la visita en su calendario y envía un recordatorio el día antes.
- Gas, humo, una fuga de agua, un bebé sin aire, un diente partido o «quiero una persona»: pasa el caso a su persona de guardia al momento.
- Cada mes repito sus conversaciones de prueba y añado las preguntas que no supo responder.

La prueba técnica es pública: el motor, 145 conversaciones de desarrollo y cuatro sets de control de 30 (cada uno escrito antes de un arreglo; las cifras publicadas son las del último, ejecutado por primera vez después), la verificación de firmas de los webhooks de Meta y Twilio, y las corridas anteriores que fallaron. [Ver el caso PP17](https://pp17-recepcionista-omnicanal.vercel.app/es/) · [Código en GitHub](https://github.com/lopezyjeremy321-gif/pp17-recepcionista-omnicanal)

## Calculadora: lo que le cuestan las llamadas perdidas

Cada valor inicial es un supuesto de demostración, no un dato de mercado. Cámbielos todos por sus números; no se envía nada a ningún sitio.

Empezar desde un ejemplo (supuestos):

Contactos perdidos al mes—

Conversaciones recuperadas—

Trabajos al mes (promedio)—

Ingresos recuperados al mes—

Ganancia bruta al mes—

Mensualidad—

Neto al mes tras la mensualidad—

El montaje se paga en—

Trabajos al mes para cubrir la mensualidad—

Con estos números superaría las conversaciones incluidas en el plan: el exceso se factura al costo.

Mes = 4,33 semanas. El resultado es una estimación a partir de sus supuestos, no una promesa de ingresos. Las fracciones son promedios mensuales (0,3 ventas al mes ≈ una cada tres meses).

## Precios

### Esencial

**US$600** montaje + **US$199**/mes

- Un canal: WhatsApp o SMS
- Respuesta a la llamada perdida (SMS en EE. UU.) o por WhatsApp (RD/LatAm)
- Responde solo con sus precios, servicios y preguntas frecuentes, en español e inglés
- Escalado a su persona de guardia
- Hasta 300 conversaciones al mes (mensajería e IA incluidas)

### Completo

**US$1.200** montaje + **US$299**/mes

- Todo lo de Esencial
- WhatsApp y SMS juntos
- Agenda en su calendario (Cal.com o Google Calendar) con recordatorios
- 50 conversaciones de prueba escritas para su negocio, repetidas cada mes
- Hasta 600 conversaciones al mes

Precios de apertura sin reseñas; costos de Meta, Twilio e IA incluidos hasta las conversaciones del plan, después al costo. 50 % del montaje al firmar.

## Onboarding: su glosario, sus preguntas frecuentes y sus servicios

El asistente solo sabe lo que usted aprueba. En una llamada de 45 minutos llenamos un archivo, un script lo revisa (sin errores ni reglas de seguridad faltantes) y usted lo aprueba antes de encenderlo.

### Servicios y precios

Lo que hace y lo que no, los precios que acepta dar por chat y lo que solo se cotiza tras la visita.

### Preguntas frecuentes

Las 15 preguntas más comunes de sus clientes, con sus palabras, y la respuesta que usted da.

### Glosario regional

Palabras dominicanas, puertorriqueñas, mexicanas o cubanas de sus clientes, para que «se está botando el agua» se trate como una fuga.

Extracto del glosario de la plantilla (negocio inventado)
| Palabra | Significado |
| chavos | dinero (Puerto Rico) |
| zafacón | cubo de basura (PR/RD); no es un servicio nuestro |
| se está botando el agua | fuga de agua (RD/PR): urgencia |
| shingle / tejas asfálticas | tipo de techo |
| calentador / boiler | calentador de agua |

[Cuestionario](https://n16-recepcionista-omnicanal.vercel.app/docs/CUESTIONARIO-ONBOARDING.md) · [Plantilla del archivo del negocio](https://n16-recepcionista-omnicanal.vercel.app/docs/plantillas/NEGOCIO-PLANTILLA.yaml)

## SMS en EE. UU.: registro A2P 10DLC y consentimiento (TCPA)

Explicación técnica en lenguaje llano, no asesoría legal. Verifique la documentación vigente de su proveedor y, si hay dudas, consulte a un abogado.

- A2P 10DLC: antes de que una aplicación envíe SMS desde un número normal de EE. UU., su empresa registra una marca (quién envía) y una campaña (para qué, cómo se da el consentimiento, la baja y la ayuda) a través del proveedor. El tráfico sin registrar paga cargos extra de los operadores y se filtra más (Twilio).
- Baja por cualquier medio razonable, respetada como máximo en 10 días hábiles; se permite un único texto de confirmación en 5 minutos (47 CFR § 64.1200). Nuestro motor para al instante y confirma una vez.
- Llamadas de venta a hogares solo entre las 8:00 y las 21:00 hora local (§ 64.1200(c)(1)). El asistente no envía ventas; los recordatorios también respetan esa franja.
- SMS a la llamada perdida: un mensaje al número que acaba de llamar, con el nombre de su empresa, sin publicidad y con STOP. No afirmamos que sea legal en todos los casos: lo revisa con su abogado antes de activarlo. Florida tiene su propia ley de llamadas de venta (FTSA).

Fuentes: [Twilio · A2P 10DLC](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc) · [47 CFR § 64.1200 (Cornell LII)](https://www.law.cornell.edu/cfr/text/47/64.1200) · [Florida Statutes § 501.059](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.059.html)

## República Dominicana: Ley 172-13 de datos personales

Explicación técnica en lenguaje llano, no asesoría legal. Verifique la documentación vigente de su proveedor y, si hay dudas, consulte a un abogado.

- El consentimiento es la regla general (libre, inequívoco, específico e informado); los datos de una relación comercial son una excepción. El primer mensaje dice quién responde y para qué se usan los datos.
- La persona puede acceder a sus datos (habeas data): el dueño puede exportar o borrar una conversación.
- La transferencia internacional exige autorización expresa o un contrato: el aviso dice que WhatsApp, Twilio y el proveedor de IA procesan los mensajes fuera de RD.
- Salud: el asistente nunca recoge historia clínica ni síntomas y nunca da consejo médico.

Fuentes: [DLA Piper · Dominican Republic](https://www.dlapiperdataprotection.com/index.html?t=law&c=DO)

## Documentos y plantillas

- [SMS en EE. UU.: A2P 10DLC y consentimiento TCPA en llano](https://n16-recepcionista-omnicanal.vercel.app/docs/A2P-10DLC-TCPA.md)
- [República Dominicana: datos personales (Ley 172-13)](https://n16-recepcionista-omnicanal.vercel.app/docs/LEY-172-13-DATOS.md)
- [Plantilla de contrato de servicio](https://n16-recepcionista-omnicanal.vercel.app/docs/CONTRATO.md)
- [Cuestionario de onboarding: glosario, FAQ, servicios](https://n16-recepcionista-omnicanal.vercel.app/docs/CUESTIONARIO-ONBOARDING.md)
- [Plantilla del archivo del negocio (YAML, validada por un script)](https://n16-recepcionista-omnicanal.vercel.app/docs/plantillas/NEGOCIO-PLANTILLA.yaml)

## Preguntas

### ¿Es una IA o un guion?

El motor de PP17 es determinista: reglas más búsqueda en su archivo, así que cada respuesta se puede explicar y medir, y no cuesta nada por mensaje. Se puede añadir un modelo de lenguaje para el tono sin tocar las reglas de seguridad.

### ¿De quién son las cuentas de WhatsApp y Twilio?

Suyas. Números, registros y datos quedan a su nombre; si se va, se lo queda todo y borramos nuestra copia.

### ¿Y si no sabe la respuesta?

Lo dice y ofrece una persona. Las preguntas sin respuesta van al informe mensual para que añada la respuesta.

### ¿Funciona con Jobber, Housecall Pro o ServiceTitan?

Hoy agenda con Cal.com o Google Calendar. La integración con software de servicio de campo depende de la API de cada uno; la compruebo para su cuenta antes de cotizar.

### ¿Cuánto cuesta una recepcionista bilingüe de WhatsApp y SMS para una empresa pequeña de aire acondicionado o plomería?

El plan Esencial cuesta US$600 de montaje más US$199 al mes, con un canal y hasta 300 conversaciones. El Completo cuesta US$1.200 de montaje más US$299 al mes, con WhatsApp y SMS juntos, agenda con recordatorios y hasta 600 conversaciones.

### ¿Qué pasa si mi negocio supera las conversaciones incluidas en el plan de la recepcionista?

El exceso se factura al costo. Los costos de Meta, Twilio e IA están incluidos hasta 300 conversaciones al mes en Esencial o 600 en Completo, y lo que pase de ahí se cobra a precio de costo.

### ¿Qué necesito darle para configurar la recepcionista de WhatsApp de mi negocio?

Sus servicios y precios, las 15 preguntas más comunes de sus clientes con su respuesta y las palabras regionales que usan. Llenamos un archivo en una llamada de 45 minutos, un script lo revisa y usted lo aprueba antes de encenderlo.

### ¿Sirve para una clínica de turismo dental en República Dominicana con pacientes que escriben desde el extranjero?

Sí, las clínicas de turismo dental y médico en RD son uno de los tres grupos para los que está hecha. Da precios orientativos, días de estancia y traslado desde el aeropuerto, y agenda según la fecha de llegada, pero nunca recoge síntomas ni da consejo médico.

### ¿Necesito el registro A2P 10DLC para que el asistente envíe SMS a mis clientes en EE. UU.?

Sí, antes de enviar SMS desde un número normal de EE. UU. su empresa registra una marca y una campaña a través del proveedor; el tráfico sin registrar paga cargos extra y se filtra más. La página lo explica en lenguaje llano y no es asesoría legal.

### ¿Cómo se paga el montaje de la recepcionista de WhatsApp y SMS?

Se paga el 50 % del montaje al firmar (US$300 en Esencial o US$600 en Completo) y el resto a la entrega, con el pago seguro de Creem. La mensualidad de US$199 o US$299 se paga aparte.

### ¿Qué envía el mensaje de llamada perdida cuando mi equipo de aire acondicionado no puede contestar?

Un solo SMS al número que acaba de llamar, con el nombre de su empresa, sin publicidad y con la opción STOP. Nunca se reenvía si la persona no contesta, y usted lo revisa con su abogado antes de activarlo.

### ¿Mis clientes pueden escribirle al asistente en spanglish?

Sí, pueden escribir en español, inglés o spanglish. Un glosario regional que usted aprueba le enseña las palabras dominicanas, puertorriqueñas, mexicanas o cubanas que usan sus clientes.

### ¿Qué pasa si un cliente escribe de noche porque huele a gas o hay humo?

Ante señales de peligro como gas, humo o chispas, el asistente remite al 911 o al número de emergencias local y avisa de inmediato a su persona de guardia.

### ¿Qué casos pasan a una persona en lugar de contestarlos el asistente?

Las urgencias como una fuga de agua, un bebé o un anciano sin aire o un diente partido, cualquier pregunta que no pueda responder con su archivo y quien pida hablar con una persona. Lo que es urgente lo define usted en el onboarding.

### ¿En qué calendarios puede agendar citas la recepcionista de WhatsApp?

En Cal.com o Google Calendar, con un recordatorio el día antes. La agenda con recordatorios va en el plan Completo.

### ¿Qué diferencia hay entre el plan Esencial y el Completo de la recepcionista?

Esencial cubre un canal, WhatsApp o SMS, y hasta 300 conversaciones al mes. Completo suma WhatsApp y SMS juntos, agenda con recordatorios, 50 conversaciones de prueba repetidas cada mes y hasta 600 conversaciones.

### ¿Cuántas conversaciones de prueba se escriben para mi negocio antes de encender el asistente?

La plantilla de contrato fija 50 conversaciones de prueba en el Completo y 20 en el Esencial, con el resultado por escrito antes de encender el servicio.

### ¿Qué recibo cada mes por la mensualidad de la recepcionista?

Mantenimiento, ajustes con las preguntas sin respuesta del mes, la repetición de sus conversaciones de prueba en el Completo y un informe breve con conversaciones, citas, escalados y preguntas sin respuesta.

### ¿Me avisan antes de pasarme de las conversaciones incluidas en mi plan?

Sí, la plantilla de contrato incluye un aviso cuando llega al 80 % de las conversaciones incluidas. Lo que pase del tope se factura al costo.

### ¿Hay contrato de permanencia para la recepcionista de WhatsApp y SMS?

No, es mes a mes y cualquiera de las partes puede terminar con 30 días de aviso por escrito. El montaje no se reembolsa una vez encendido el servicio.

### ¿Cuándo se paga la segunda mitad del montaje de la recepcionista?

La plantilla de contrato fija el 50 % al firmar y el 50 % al encender el servicio. La mensualidad se paga por adelantado con Creem.

### ¿Durante cuánto tiempo se mantiene el precio de apertura para mi negocio?

La plantilla de contrato respeta el precio de apertura durante 12 meses para ese cliente.

### ¿Quién paga las cuotas de WhatsApp Business, Twilio y el registro A2P 10DLC?

Las cuentas, los números y el registro están a su nombre y usted paga sus cuotas directamente, salvo los costos de mensajería e IA incluidos hasta las conversaciones de su plan.

### ¿La recepcionista envía promociones o mensajes masivos de mi negocio?

No. No envía mensajes masivos, promocionales ni en frío, nunca escribe a quien se dio de baja y nunca usa el número de una llamada perdida para promociones.

### ¿Qué palabras de baja reconoce el asistente además de STOP?

Reconoce STOP, BAJA, UNSUBSCRIBE, CANCEL, END, QUIT y PARAR, se detiene al instante y envía una sola confirmación. Después no envía nada más, ni siquiera recordatorios.

### ¿A qué hora envía el asistente los recordatorios de citas?

Los mensajes no urgentes que inicia el sistema, como los recordatorios, se limitan a las 8:00–21:00 de la hora local del cliente.

### ¿La recepcionista por SMS puede funcionar antes de que aprueben mi registro A2P 10DLC?

El SMS solo se enciende cuando la marca y la campaña están aprobadas; mientras tanto, la recepcionista puede funcionar solo por WhatsApp.

### Soy contratista independiente sin EIN: ¿puedo registrarme igual en A2P 10DLC?

Twilio ofrece una vía Sole Proprietor para quien no tiene número fiscal en EE. UU. y Canadá, con una campaña por marca y un volumen diario limitado. Sirve a un contratista individual que empieza, no a una empresa con varios técnicos.

### ¿Me afecta la ley de solicitaciones telefónicas de Florida si soy contratista en Miami?

Florida tiene su propia ley para llamadas y textos de venta. La recepcionista no hace ventas en frío, pero un contratista de Florida que quiera enviar promociones debe revisarlo con su abogado; esto no es asesoría legal.

### ¿Puede usar la recepcionista una clínica médica en Estados Unidos?

No. Las clínicas médicas de EE. UU. quedan fuera porque HIPAA no entra en lo que cubre este servicio.

### ¿La recepcionista sirve para un salón de belleza o una barbería?

No, los salones de belleza, las barberías y los talleres pequeños no encajan en este servicio porque suelen regatear y cancelar.

### ¿Para qué contratistas está pensada la recepcionista bilingüe?

Para empresas hispanas de aire acondicionado, plomería, techos, electricidad y control de plagas con 2 a 15 técnicos en Florida, Texas, Arizona o California.

### ¿Sirve para una inmobiliaria en República Dominicana con compradores que escriben desde Nueva York o Madrid?

Sí, el sector inmobiliario para la diáspora en RD y Latinoamérica es uno de sus tres grupos. Responde sobre zonas, rangos de precio y requisitos y agenda un recorrido presencial o por video.

### ¿El asistente puede dar un precio distinto de los que yo aprobé?

No. Solo cotiza con su lista de precios aprobada, no cierra contratos y avisa cuando un trabajo solo se cotiza después de una visita.

### ¿Cómo funciona la calculadora de llamadas perdidas a ingresos?

Usted pone las llamadas por semana, el porcentaje que pierde, la tasa de respuesta y de cierre, el valor del trabajo y el margen, y estima trabajos recuperados, ganancia bruta, neto tras la mensualidad y recuperación del montaje. Corre en su navegador y no envía nada.

### ¿Los valores por defecto de la calculadora son datos reales del mercado?

No. Cada valor inicial es un supuesto de demostración marcado junto a su campo; cámbielo por sus propias cifras. El resultado es una estimación, no una promesa de ingresos.

### ¿El chat de la clínica dental de la página es de un paciente real?

No. Clínica Dental Costa Ámbar es un negocio de demostración, y el chat se grabó del motor de PP17 para mostrar cómo se agenda por fecha de llegada.

### ¿Cómo se probó el motor de la recepcionista antes de ofrecerlo a negocios?

En el proyecto PP17, con 145 conversaciones de desarrollo y cuatro sets de control de 30, cada uno escrito antes de una corrección. Las cifras publicadas salen del último set, corrido una vez tras la corrección, y muestran cero consejos prohibidos.

### ¿Qué le pregunta el asistente a un paciente de turismo dental antes de agendar la evaluación?

Solo el nombre, la fecha de llegada y el tratamiento que le interesa. Nunca recoge historia clínica, síntomas ni fotos; lo clínico va por los canales de la clínica.

### ¿Cómo afecta la Ley 172-13 de República Dominicana a una clínica que usa un asistente de WhatsApp?

El consentimiento es la regla general, las personas pueden acceder a sus datos y la transferencia internacional necesita autorización o un contrato, así que el primer mensaje dice quién responde, para qué son los datos y que se procesan fuera de RD. Esto no es asesoría legal.

### ¿Un paciente puede pedir que la clínica borre su conversación de WhatsApp?

Sí. El dueño puede exportar o borrar la conversación de una persona desde el registro, y el aviso de privacidad en borrador indica escribir BORRAR o llamar al negocio.

### ¿Cuánto tiempo se guardan las conversaciones de los clientes?

90 días por defecto y después se borran. Al terminar el contrato, las conversaciones se entregan en un archivo y se borran en 30 días, con confirmación por escrito.

### ¿Qué pasa con mis números y mis datos si dejo de usar la recepcionista?

Los números, los registros y los datos están a su nombre, así que se quedan con usted. Las conversaciones se entregan en un archivo y nuestra copia se borra en 30 días, con confirmación por escrito.

### ¿Quién es responsable de tener el consentimiento para escribir a mis clientes?

Usted, como responsable de los datos; yo actúo como encargado y sigo sus instrucciones. El sistema registra con fecha cada alta, baja y mensaje para que pueda exportarlo.

### ¿Me avisan si hay un incidente de seguridad con la recepcionista?

Sí, la plantilla de contrato fija un aviso en 72 horas desde que el proveedor conoce el incidente.

### ¿Cómo se protegen los mensajes de WhatsApp y Twilio frente a peticiones falsas?

Se verifican las firmas de los webhooks de Meta y Twilio, el acceso es con cuentas individuales y las conversaciones se guardan solo por un tiempo limitado.

### ¿Necesito plantillas de mensajes de WhatsApp aprobadas por Meta?

El montaje incluye enviar sus plantillas de WhatsApp a aprobación de Meta y conectar WhatsApp Business Platform en sus propias cuentas.

### ¿Qué pasa con las preguntas que el asistente no supo responder?

Van al informe mensual, y las respuestas que usted aprueba se añaden a su archivo para que pueda contestarlas la próxima vez.

### ¿La llamada de onboarding tiene que ser en inglés?

No, el onboarding se puede hacer en español o en inglés, en una llamada de 45 minutos o por escrito, y el resultado es un archivo que usted aprueba antes de encender.

### ¿Qué datos de mi empresa hacen falta para registrar la marca en A2P 10DLC?

El nombre legal de la empresa, el EIN, la dirección y la web para la marca. La campaña describe el propósito, el alta, la baja, la ayuda y mensajes de ejemplo; la redactamos juntos y usted la aprueba.

### ¿Puedo ver el código de la recepcionista antes de contratar?

Sí, el motor de PP17 y este proyecto están en GitHub; el código tiene licencia MIT y el caso de estudio de PP17 es público.

### ¿La recepcionista funciona con números gratuitos (toll-free) o códigos cortos?

Los números toll-free y los códigos cortos no usan 10DLC; tienen su propio proceso de registro con el proveedor, como menciona la explicación de A2P de la página.

### ¿Responde la recepcionista si pierdo un trabajo por una respuesta equivocada?

La plantilla de contrato limita la responsabilidad total del proveedor a lo pagado en los 3 meses anteriores, y ninguna parte responde de lucro cesante. Usted responde de lo que aprueba en su archivo del negocio.

### ¿Desde dónde se presta el servicio de recepcionista y en qué zona horaria?

Desde República Dominicana (UTC-4), por Jeremy López de Jeiperd Solutions, con contacto por correo o una llamada reservada de 15 minutos.

## Contratar

Pago seguro con Creem (comercio registrado: se ocupa de impuestos y facturas). Lo marcado «50% deposit» se paga dos veces: al empezar y a la entrega. Lo que va con presupuesto a medida se paga con un enlace que va con su presupuesto.

- [WhatsApp + SMS receptionist · Essential setup · 50% deposit · US$300](https://www.creem.io/payment/prod_7El6KxByhjQDJVsqvFl6rz)
- [WhatsApp + SMS receptionist · Complete setup · 50% deposit · US$600](https://www.creem.io/payment/prod_41aaurTKqS3TxToE3nGW6A)
- [WhatsApp + SMS receptionist · Essential monthly · US$199/mes](https://www.creem.io/payment/prod_4sAGvtivXAepF6It924LmL)
- [WhatsApp + SMS receptionist · Complete monthly · US$299/mes](https://www.creem.io/payment/prod_3Irc6V2qlXGF9KMuTRjDoM)

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agenda 15 minutos](https://cal.com/viralclip-studio/15min)
