# SMS en EE. UU.: registro A2P 10DLC y consentimiento (TCPA) explicados en llano

> **No es asesoría legal.** Es la explicación técnica de cómo se monta el recepcionista y qué decisiones tomamos para no escribir a quien no debemos. Antes del primer cliente real, verifique con la documentación vigente del proveedor (Twilio u otro) y, si hay dudas, con un abogado de EE. UU. Las normas y las políticas de los operadores cambian.
>
> *Not legal advice. A plain-language technical explanation; verify with your provider's current documentation and a US lawyer.*

Fuentes abiertas el 2026-12-02:
- Twilio, «A2P 10DLC»: https://www.twilio.com/docs/messaging/compliance/a2p-10dlc
- 47 CFR § 64.1200 (reglamento de la FCC que desarrolla la TCPA), texto en Cornell LII: https://www.law.cornell.edu/cfr/text/47/64.1200
- Florida Statutes § 501.059 (Florida Telephone Solicitation Act): http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.059.html

## 1. Qué es A2P 10DLC
Cuando una aplicación (no una persona desde su teléfono) envía SMS desde un número normal de 10 dígitos de EE. UU., los operadores lo tratan como tráfico **A2P** («de aplicación a persona»). Para que esos mensajes no se filtren, el remitente registra dos cosas a través de su proveedor:

| Registro | Qué contiene | Quién lo aporta |
|---|---|---|
| **Marca (Brand)** | Quién envía: nombre legal de la empresa, EIN (número fiscal), dirección, web | **El cliente** (es su empresa la que escribe) |
| **Campaña (Campaign)** | Para qué se escribe, **cómo se da el consentimiento (opt-in), cómo se da de baja (opt-out) y cómo se pide ayuda**, y mensajes de ejemplo | Lo redactamos juntos; el cliente lo aprueba |

Lo que dice Twilio (fuente arriba): el tráfico sin registrar desde un número 10DLC paga **cargos adicionales de los operadores**, y el registrado tiene **menos filtrado y más capacidad**. Hay una vía de **Sole Proprietor** para quien no tiene número fiscal (solo EE. UU. y Canadá), con **una campaña por marca** y un volumen diario limitado; sirve para un contratista individual que empieza, no para una empresa con varios técnicos. Los números gratuitos (toll-free) y los códigos cortos no usan 10DLC: tienen su propio proceso con el proveedor.

**En el montaje:** el registro de marca y campaña se hace **antes** de encender el SMS; mientras se aprueba, el recepcionista funciona solo por WhatsApp. Las cuotas de registro y de los operadores las paga el cliente (o van incluidas con tope, según el contrato).

### Borrador de descripción de campaña (para el registro)
> *Customer care for {{empresa}}. The business sends one text to a caller whose call it could not answer, and replies to customers who text the business number, to answer questions about services, prices and hours and to book visits. Opt-in: the customer calls or texts the business first. Opt-out: reply STOP. Help: reply HELP. No marketing messages.*

Mensajes de ejemplo (los mismos que usa el motor de PP17):
1. «Hola, le escribe el asistente virtual de {{empresa}}: vimos su llamada perdida. ¿En qué le podemos ayudar? Responda por aquí. (Responda STOP para no recibir más mensajes.)»
2. «Listo: visita de diagnóstico el jueves 3 de diciembre a las 11:00 a nombre de {{nombre}}.»

## 2. Consentimiento (TCPA): qué hace el recepcionista y qué no
La TCPA y el reglamento de la FCC regulan llamadas y textos automatizados. Lo que comprobamos en el texto del reglamento (§ 64.1200):
- **Baja por cualquier medio razonable** (no solo la palabra exacta «STOP»), y hay que respetarla **en un plazo razonable que no exceda 10 días hábiles** (§ 64.1200(a)(10)–(11)). → *Nuestro motor la aplica al instante* y reconoce STOP, BAJA, UNSUBSCRIBE, CANCEL, END, QUIT y PARAR.
- Tras una baja, un **único texto de confirmación** se presume dentro del consentimiento si se envía **en los 5 minutos** siguientes (§ 64.1200(a)(12)). → *El motor confirma una vez, al momento, y no vuelve a escribir.*
- Las **llamadas de venta (telephone solicitations)** a residencias no pueden hacerse **antes de las 8:00 ni después de las 21:00** hora local del destinatario (§ 64.1200(c)(1)). → *El recepcionista no envía mensajes de venta; aun así, los mensajes no urgentes que inicia el sistema (recordatorios) se limitan a 8:00–21:00 hora local del cliente.*

**El «text-back» de llamada perdida.** Es un solo SMS al número que **acaba de llamar a la empresa** y no fue atendido, identificando a la empresa, sin publicidad y con la opción de baja. Es la decisión más conservadora que conocemos para este caso de uso, pero **no afirmamos que sea legal en todos los supuestos**: que la persona haya llamado no equivale automáticamente a consentimiento escrito para todo tipo de mensajes. Por eso: (1) nunca se envía a quien se dio de baja, (2) nunca se reenvía si no contesta, (3) nunca se usa ese número para promociones, y (4) el cliente lo revisa con su abogado antes de activarlo.

**Florida.** La Florida Telephone Solicitation Act (§ 501.059) regula las llamadas y textos de **venta** con reglas propias; define el «consentimiento expreso previo por escrito» y admite como firma un acto como **responder afirmativamente** a recibir textos (§ 501.059(1)(g)–(h)). El recepcionista no hace ventas en frío, pero un contratista de Miami u Orlando debe revisarlo con su abogado si quiere enviar promociones.

## 3. Lo que nunca hacemos
- Mensajes masivos o en frío por SMS o WhatsApp (tampoco en la prospección de Jeremy: ver `PROSPECCION.md`).
- Escribir a quien se dio de baja, ni siquiera recordatorios.
- Comprar listas de teléfonos o «importar» contactos para escribirles.
- Prometer que el sistema «cumple la ley»: el cliente es el responsable de su consentimiento; nosotros dejamos el registro de cada alta, baja y mensaje con fecha para que pueda demostrarlo.

## 4. Lista de comprobación antes de encender el SMS
- [ ] Marca y campaña A2P 10DLC aprobadas en el proveedor (capturas en el expediente del cliente).
- [ ] Textos de opt-in, opt-out y HELP iguales a los registrados.
- [ ] Primer mensaje identifica a la empresa y dice cómo darse de baja (lo comprueba `recepcionista/onboarding.py`).
- [ ] Horario de envío 8:00–21:00 hora local configurado.
- [ ] Prueba con un número propio: STOP → confirmación única → ningún mensaje más (también recordatorios).
- [ ] El cliente leyó este documento y lo revisó con su abogado si lo necesita (firma en el contrato, cláusula 6).
