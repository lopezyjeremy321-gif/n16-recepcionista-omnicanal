# República Dominicana: datos personales (Ley 172-13) en el recepcionista

> **No es asesoría legal.** Resumen técnico para clínicas de turismo dental o médico e inmobiliarias en RD que usan el recepcionista por WhatsApp. Verifique con un abogado dominicano. *Not legal advice.*

Fuente abierta el 2026-12-02: DLA Piper, «Data protection laws of the world — Dominican Republic»: https://www.dlapiperdataprotection.com/index.html?t=law&c=DO (resume la Ley n.º 172-13 sobre protección de datos de carácter personal, del 13 de diciembre de 2013).

## Qué dice la ley, según esa fuente, y qué hacemos
| La ley (resumen de la fuente) | En el recepcionista |
|---|---|
| El **consentimiento** es la regla general: libre, inequívoco, específico e informado. Hay excepciones, entre ellas los datos que nacen de una relación comercial o contractual. | El paciente o comprador escribe primero. El primer mensaje dice quién responde, para qué se usan los datos (citas y cotizaciones) y cómo pedir que se borren. |
| El titular puede **acceder** a sus datos y saber para qué se usan; existe la acción de **habeas data**. | El dueño puede exportar o borrar la conversación de una persona desde el registro. Plazo de respuesta interno: 10 días hábiles **[inferencia: propuesta nuestra, no plazo legal]**. |
| El responsable (y el encargado) deben aplicar **medidas técnicas y organizativas de seguridad**; no se guardan datos en sistemas sin condiciones de integridad y seguridad. | Firmas de webhook verificadas, acceso con cuentas individuales, retención limitada (90 días por defecto) y borrado al terminar el contrato. |
| **Transferencia internacional** solo con autorización expresa del titular o cuando es necesaria para un contrato entre el titular y el responsable. | WhatsApp (Meta), Twilio y el proveedor de IA procesan los datos **fuera de RD**. El aviso de privacidad lo dice expresamente y el contrato lo documenta. |
| No hay registro general obligatorio ni autoridad de datos dedicada; Pro Consumidor atiende asuntos de consumo. No hay obligación legal de notificar brechas. | Por contrato, avisamos al cliente de cualquier incidente en 72 horas **[inferencia]**, aunque la ley no lo exija. |

## Datos de salud (turismo dental/médico)
- El asistente **no recoge historia clínica, síntomas ni fotos** y **no da consejo médico**: escala a la persona de la clínica (en el QA de PP17: 0 consejos prohibidos dados).
- Pide solo nombre, fecha de llegada y tratamiento de interés. Lo clínico va por los canales de la clínica.
- Si la clínica trabaja con aseguradoras o socios de EE. UU., puede haber otras normas aplicables: consulte a un abogado. Por eso N16 no se vende a clínicas de EE. UU.

## Texto de aviso (borrador para el primer mensaje o el enlace de privacidad)
> ES: «Le responde el asistente virtual de {{empresa}}. Usamos su nombre, su número y lo que nos escriba solo para darle información y agendar su cita. Sus mensajes se procesan con WhatsApp (Meta) y otros proveedores fuera de la República Dominicana. Guardamos la conversación {{90}} días. Para ver o borrar sus datos, escriba BORRAR o llame al {{teléfono}}.»
>
> EN: “You're chatting with {{business}}'s virtual assistant. We use your name, number and messages only to give you information and book your appointment. Messages are processed by WhatsApp (Meta) and other providers outside the Dominican Republic. We keep the conversation for {{90}} days. To see or delete your data, text DELETE or call {{phone}}.”
