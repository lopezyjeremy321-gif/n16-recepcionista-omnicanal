# N16 · Omnichannel receptionist (WhatsApp + SMS) in Spanish and English

A service for **Hispanic contractors in the US** (HVAC, plumbing, roofing) and **dental/medical tourism and real estate in the Dominican Republic and Latin America**: when nobody can pick up, the assistant replies by SMS or WhatsApp **only from the business's approved information**, books the visit and **hands emergencies to a person**. It never gives medical, legal or financial advice.

Page: https://n16-recepcionista-omnicanal.vercel.app/whatsapp-sms-receptionist/ · Spanish: https://n16-recepcionista-omnicanal.vercel.app/es/recepcionista-whatsapp-sms/ · [README en español](README.md)

Technical proof (not modified by this repo): **PP17** https://pp17-recepcionista-omnicanal.vercel.app — on 30 control conversations never used for tuning: **92.9%** correct answers with citation, **100%** escalations when needed, **0** prohibited advice.

## What's here
- **Missed calls → revenue calculator** (`recepcionista/calculadora.py` = `web/calculadora.js`, compared with `node` in tests). **Every starting value is a demo assumption**, labeled next to each field.
- **Business onboarding**: questionnaire (services, FAQ, regional glossary, emergencies, consent) and a YAML template in the PP17 engine format, checked by `recepcionista/onboarding.py`.
- **US SMS**: A2P 10DLC and TCPA consent explained with sources (Twilio, 47 CFR § 64.1200, Florida § 501.059). **Not legal advice.**
- **DR**: Law 172-13 on personal data applied to the receptionist (source: DLA Piper).
- Contract, draft outreach, CRM, platform copy, Creem products (in `negocio/`, mostly in Spanish).

## Prices [inference, pending approval]
Essential US$600 + US$199/month (one channel, 300 conversations) · Complete US$1,200 + US$299/month (WhatsApp + SMS, booking, 600 conversations).

## Verification (`verificacion/resultados.json`)
Browser calculator = Python in 4 cases · axe **0 violations** in EN/ES, light/dark · mobile 390 px without horizontal scroll · 0 JS errors · 13 tests pass. **No real message was sent**: there are no WhatsApp or Twilio accounts.

## License
Code MIT. Fonts Familjen Grotesk, Mulish and Spline Sans Mono under the SIL Open Font License 1.1.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
