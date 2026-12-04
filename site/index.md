---
title: "WhatsApp and SMS receptionist for contractors | Jeiperd"
description: "Bilingual missed-call text-back: answers from your price list, books visits, escalates to a person. From US$600 setup + US$199/month. Run your numbers."
url: "https://n16-recepcionista-omnicanal.vercel.app/whatsapp-sms-receptionist/"
lang: "en"
updated: "2026-12-04"
---

## Who it's for

### Hispanic contractors in the US

HVAC, plumbing, roofing, electrical, pest control with 2–15 technicians in Florida, Texas, Arizona or California. Missed-call text-back by SMS, emergencies to the on-call tech.

### Dental and medical tourism in the DR

Clinics serving the diaspora and visitors: guide prices, how many days to stay, airport pickup and booking by arrival date. No medical advice, ever.

### Real estate for the diaspora (DR/LatAm)

Questions from New York or Madrid at 11 p.m.: areas, price ranges, requirements and a tour booked in person or by video.

Not for beauty salons, barbershops or small repair shops (they haggle and cancel), and not for US medical clinics (HIPAA is out of scope).

## How it works

- A call goes unanswered: the caller gets one text that names your business and says how to opt out.
- The customer writes in Spanish, English or Spanglish. The assistant answers only from your approved file and cites the section internally.
- It books the visit in your calendar and sends a reminder the day before.
- Gas, smoke, water leaks, a baby without AC, a broken tooth, or “I want a person”: it hands the case to your on-call person right away.
- Every month I re-run your test conversations and add the questions it couldn't answer.

The technical proof is public: the engine, 145 development conversations and four control sets of 30 (each written before a fix; the published figures come from the latest one, run for the first time after it), signature checks for Meta and Twilio webhooks, and the earlier runs that failed. [See the PP17 case study](https://pp17-recepcionista-omnicanal.vercel.app/) · [Code on GitHub](https://github.com/lopezyjeremy321-gif/pp17-recepcionista-omnicanal)

## Calculator: what missed calls cost you

Every starting value is a demo assumption, not market data. Replace each one with your own numbers; nothing is sent anywhere.

Start from an example (assumptions):

Missed contacts a month—

Conversations recovered—

Jobs a month (average)—

Revenue recovered a month—

Gross profit a month—

Monthly fee—

Net a month after the fee—

Setup paid back in—

Jobs a month to cover the fee—

With these numbers you'd go over the plan's included conversations: the extra is billed at cost.

Month = 4.33 weeks. Results are an estimate from your assumptions, not a promise of income. Fractions are monthly averages (0.3 sales a month ≈ one every three months).

## Prices

### Essential

**US$600** setup + **US$199**/month

- One channel: WhatsApp or SMS
- Missed-call text-back (SMS, US) or WhatsApp reply (DR/LatAm)
- Answers only from your own price list, services and FAQ, in Spanish and English
- Escalation to your on-call person
- Up to 300 conversations a month (messaging and AI costs included)

### Complete

**US$1,200** setup + **US$299**/month

- Everything in Essential
- WhatsApp and SMS together
- Booking into your calendar (Cal.com or Google Calendar) with reminders
- 50 test conversations written for your business, re-run every month
- Up to 600 conversations a month

Opening prices without reviews; Meta, Twilio and AI costs included up to the plan's conversations, then at cost. 50% of setup on signing.

## Onboarding: your glossary, FAQ and services

The assistant only knows what you approve. In a 45-minute call we fill one file, a script checks it (no errors, no missing safety rules) and you sign off before it goes live.

### Services and prices

What you do and don't do, prices you're happy to give by chat, what's only quoted after a visit.

### Frequently asked questions

Your customers' 15 most common questions, in their own words, with your answer.

### Regional glossary

Dominican, Puerto Rican, Mexican or Cuban words your customers use, so “se está botando el agua” is treated as a leak.

Glossary excerpt from the template (fictional business)
| Word | Meaning |
| chavos | dinero (Puerto Rico) |
| zafacón | cubo de basura (PR/RD); no es un servicio nuestro |
| se está botando el agua | fuga de agua (RD/PR): urgencia |
| shingle / tejas asfálticas | tipo de techo |
| calentador / boiler | calentador de agua |

[Questionnaire](https://n16-recepcionista-omnicanal.vercel.app/docs/CUESTIONARIO-ONBOARDING.md) · [Business file template](https://n16-recepcionista-omnicanal.vercel.app/docs/plantillas/NEGOCIO-PLANTILLA.yaml)

## Texting in the US: A2P 10DLC and TCPA consent

Plain-language technical explanation, not legal advice. Check your provider's current documentation and, if in doubt, a lawyer.

- A2P 10DLC: before an app texts from a regular US number, your business registers a brand (who sends) and a campaign (why, how people opt in, opt out and get help) through the provider. Unregistered traffic pays extra carrier fees and is filtered more (Twilio).
- Opt-out by any reasonable means, honored within 10 business days at most; a single confirmation text within 5 minutes is allowed (47 CFR § 64.1200). Our engine stops immediately and confirms once.
- Sales calls to homes only between 8 a.m. and 9 p.m. local time (§ 64.1200(c)(1)). The assistant sends no sales messages; reminders also stay within that window.
- Missed-call text-back: one message to the number that just called, naming your business, no marketing, with STOP. We don't claim that's lawful in every case: you review it with your lawyer before we switch it on. Florida has its own telephone solicitation law (FTSA).

Sources: [Twilio · A2P 10DLC](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc) · [47 CFR § 64.1200 (Cornell LII)](https://www.law.cornell.edu/cfr/text/47/64.1200) · [Florida Statutes § 501.059](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0500-0599/0501/Sections/0501.059.html)

## Dominican Republic: Law 172-13 on personal data

Plain-language technical explanation, not legal advice. Check your provider's current documentation and, if in doubt, a lawyer.

- Consent is the general rule (free, unequivocal, specific, informed); data from a commercial relationship is an exception. The first message says who is answering and what the data is for.
- People can access their data (habeas data): the owner can export or delete a conversation.
- International transfer needs express authorization or a contract: the notice says WhatsApp, Twilio and the AI provider process messages outside the DR.
- Health: the assistant never collects medical history or symptoms and never gives medical advice.

Sources: [DLA Piper · Dominican Republic](https://www.dlapiperdataprotection.com/index.html?t=law&c=DO)

## Documents and templates

- [US SMS: A2P 10DLC and TCPA consent, in plain language (Spanish)](https://n16-recepcionista-omnicanal.vercel.app/docs/A2P-10DLC-TCPA.md)
- [Dominican Republic: personal data (Law 172-13) (Spanish)](https://n16-recepcionista-omnicanal.vercel.app/docs/LEY-172-13-DATOS.md)
- [Service contract template (Spanish)](https://n16-recepcionista-omnicanal.vercel.app/docs/CONTRATO.md)
- [Onboarding questionnaire: glossary, FAQ, services (Spanish)](https://n16-recepcionista-omnicanal.vercel.app/docs/CUESTIONARIO-ONBOARDING.md)
- [Business file template (YAML, validated by a script)](https://n16-recepcionista-omnicanal.vercel.app/docs/plantillas/NEGOCIO-PLANTILLA.yaml)

## Questions

### Is it an AI or a script?

The PP17 engine is deterministic: rules plus search in your file, so every answer can be explained and measured and costs nothing per message. A language model can be plugged in for tone without touching the safety rules.

### Whose WhatsApp and Twilio accounts?

Yours. Numbers, registrations and data stay in your name; if you leave, you keep everything and we delete our copy.

### What if it doesn't know?

It says so and offers a person. Unanswered questions go into the monthly report so you can add the answer.

### Does it work with Jobber, Housecall Pro or ServiceTitan?

Booking works today with Cal.com or Google Calendar. Integration with field-service software depends on each vendor's API; I check it for your account before quoting.

### How much does a bilingual WhatsApp and SMS receptionist cost for a small HVAC or plumbing company?

Essential is US$600 setup plus US$199 a month for one channel and up to 300 conversations. Complete is US$1,200 setup plus US$299 a month with WhatsApp and SMS together, calendar booking with reminders and up to 600 conversations.

### What happens if my business goes over the conversations included in the receptionist plan?

The extra is billed at cost. Meta, Twilio and AI costs are included up to 300 conversations a month on Essential or 600 on Complete, and anything beyond that is passed through at cost.

### What do I need to give you to set up the WhatsApp receptionist for my business?

Your services and prices, your customers' 15 most common questions with your answers, and the regional words they use. We fill one file in a 45-minute call, a script checks it and you sign it off before it goes live.

### Can a dental tourism clinic in the Dominican Republic use the receptionist for patients writing from abroad?

Yes, dental and medical tourism clinics in the DR are one of the three groups it is built for. It gives guide prices, how many days to stay and airport pickup, and books by arrival date, but it never collects symptoms or gives medical advice.

### Do I need A2P 10DLC registration before an assistant can text my customers in the US?

Yes, before an app texts from a regular US number your business registers a brand and a campaign through the provider; unregistered traffic pays extra carrier fees and is filtered more. The page explains this in plain language and it is not legal advice.

### How do I pay for the setup of the WhatsApp and SMS receptionist?

You pay 50% of the setup on signing (US$300 for Essential or US$600 for Complete) and the rest on delivery, through Creem's secure checkout. The monthly fee of US$199 or US$299 is a separate payment.

### What does the missed-call text-back send when my HVAC crew can't answer the phone?

One text to the number that just called, naming your business, with no marketing and a STOP option. It is never resent if the caller doesn't reply, and you review it with your lawyer before it is switched on.

### Can my customers write to the assistant in Spanglish?

Yes, customers can write in Spanish, English or Spanglish. A regional glossary you approve teaches it the Dominican, Puerto Rican, Mexican or Cuban words your customers use.

### What happens when a customer texts about a gas smell or smoke at night?

Danger signs such as gas, smoke or sparks get a message to call 911 or the local emergency number, and your on-call person is alerted right away.

### Which situations get handed to a person instead of being answered by the assistant?

Emergencies like a water leak, a baby or elderly person without AC or a broken tooth, any question it can't answer from your file, and anyone who asks for a person. You define what counts as urgent in onboarding.

### Which calendars can the WhatsApp receptionist book appointments into?

Cal.com or Google Calendar, with a reminder sent the day before. Calendar booking with reminders is part of the Complete plan.

### What is the difference between the Essential and Complete receptionist plans?

Essential covers one channel, WhatsApp or SMS, up to 300 conversations a month. Complete adds WhatsApp and SMS together, calendar booking with reminders, 50 test conversations re-run every month and up to 600 conversations.

### How many test conversations are written for my business before the assistant goes live?

The contract template sets 50 test conversations for Complete and 20 for Essential, with the result in writing before the service is switched on.

### What do I get every month for the receptionist's monthly fee?

Maintenance, adjustments using the month's unanswered questions, a re-run of your test conversations on Complete, and a short report with conversations, bookings, escalations and unanswered questions.

### Will I be warned before going over the conversations included in my plan?

Yes, the contract template includes a notice when you reach 80% of the included conversations. Anything above the cap is billed at cost.

### Is there a long-term contract for the WhatsApp and SMS receptionist?

No, it runs month to month and either side can end it with 30 days' written notice. The setup fee is not refundable once the service has been switched on.

### When do I pay the second half of the receptionist setup?

The contract template sets 50% on signing and 50% when the service is switched on. The monthly fee is paid in advance through Creem.

### How long are the opening prices for the receptionist kept for my business?

The contract template keeps the opening price for 12 months for that client.

### Who pays the WhatsApp Business, Twilio and A2P 10DLC registration fees?

The accounts, numbers and registration are in your name and you pay their fees directly, except the messaging and AI costs included up to your plan's conversations.

### Does the receptionist send promotions or bulk text messages for my business?

No. It sends no bulk, promotional or cold messages, never writes to someone who opted out and never uses a missed-call number for promotions.

### Which opt-out words does the assistant recognize besides STOP?

It recognizes STOP, BAJA, UNSUBSCRIBE, CANCEL, END, QUIT and PARAR, stops immediately and sends one confirmation. After that it sends nothing more, not even reminders.

### What time of day does the assistant send appointment reminders?

Non-urgent messages the system starts, such as reminders, stay between 8 a.m. and 9 p.m. in the customer's local time.

### Can the SMS receptionist start working before my A2P 10DLC registration is approved?

SMS is switched on only after the brand and campaign are approved; while it is pending, the receptionist can run on WhatsApp only.

### I'm a one-person contractor without an EIN: can I still register for A2P 10DLC?

Twilio offers a Sole Proprietor path for senders without a tax ID in the US and Canada, with one campaign per brand and a limited daily volume. It suits a solo contractor starting out, not a company with several techs.

### Does the Florida Telephone Solicitation Act matter for a Miami contractor using text-back?

Florida has its own law for sales calls and texts. The receptionist does no cold sales, but a Florida contractor who wants to send promotions should review it with a lawyer; this is not legal advice.

### Can the receptionist be used by a medical clinic in the United States?

No. US medical clinics are out of scope because HIPAA is outside what this service covers.

### Is the receptionist a good fit for a beauty salon or a barbershop?

No, beauty salons, barbershops and small repair shops are not a fit for this service, because they tend to haggle and cancel.

### Which contractors is the bilingual receptionist designed for?

Hispanic-owned HVAC, plumbing, roofing, electrical and pest control companies with 2 to 15 technicians in Florida, Texas, Arizona or California.

### Can a real estate agency in the Dominican Republic use it for buyers writing from New York or Madrid?

Yes, real estate for the diaspora in the DR and Latin America is one of its three groups. It answers about areas, price ranges and requirements and books a tour in person or by video.

### Will the assistant quote a different price than the ones I approved?

No. It only quotes from your approved price list, doesn't close contracts and says when a job is only priced after a visit.

### How does the missed calls revenue calculator work?

You enter weekly calls, the share you miss, reply and closing rates, job value and margin, and it estimates recovered jobs, gross profit, net after the fee and payback. It runs in your browser and sends nothing.

### Are the default numbers in the missed-call calculator real market data?

No. Every starting value is a demo assumption labeled next to its field; replace them with your own numbers. The result is an estimate, not a promise of income.

### Does the dental clinic chat on the page come from a real patient?

No. Clínica Dental Costa Ámbar is a demo business, and the chat was recorded from the PP17 engine to show how booking by arrival date works.

### How was the receptionist engine tested before being offered to businesses?

In the PP17 project, with 145 development conversations and four control sets of 30, each written before a fix. The published figures come from the latest set, run once after the fix, and show zero prohibited advice.

### What does the assistant ask a dental tourism patient before booking an evaluation?

Only the name, arrival date and treatment of interest. Medical history, symptoms and photos are never collected; anything clinical goes through the clinic's own channels.

### How does Dominican Law 172-13 affect a clinic using a WhatsApp assistant?

Consent is the general rule, people can access their data, and international transfers need authorization or a contract, so the first message says who answers, what the data is for and that it is processed outside the DR. This is not legal advice.

### Can a patient ask the clinic to delete their WhatsApp conversation?

Yes. The owner can export or delete one person's conversation from the log, and the draft privacy notice tells people to text DELETE or call the business.

### How long are customer conversations stored by the receptionist?

90 days by default, then deleted. When the contract ends, conversations are handed over in a file and deleted within 30 days, with written confirmation.

### What happens to my numbers and data if I stop using the receptionist?

Numbers, registrations and data are in your name, so you keep them. Conversations are delivered in a file and our copy is deleted within 30 days, confirmed in writing.

### Who is responsible for having consent to text my customers?

You are, as the data controller; I act as processor and follow your instructions. The system logs every opt-in, opt-out and message with a date so you can export it.

### Will I be told if there is a security incident with the receptionist?

Yes, the contract template sets a notice to you within 72 hours of the provider learning of an incident.

### How are incoming WhatsApp and Twilio messages protected from fake requests?

Webhook signatures from Meta and Twilio are verified, access uses individual accounts and conversations are kept only for a limited time.

### Do I need WhatsApp message templates approved by Meta?

Setup includes submitting your WhatsApp templates to Meta for approval and connecting the WhatsApp Business Platform in your own accounts.

### What happens to the questions the assistant could not answer?

They go into the monthly report, and the answers you approve are added to your file so it can answer them next time.

### Does the onboarding call have to be in English?

No, onboarding can be done in Spanish or English, in a 45-minute call or in writing, and the result is one file you approve before going live.

### What information about my business is needed for A2P 10DLC brand registration?

The legal company name, EIN, address and website for the brand. The campaign describes the purpose, opt-in, opt-out, help and sample messages; we draft it together and you approve it.

### Can I see the receptionist's code before hiring?

Yes, the PP17 engine and this project are on GitHub; the code is under the MIT license and the PP17 case study is public.

### Does the receptionist work with toll-free or short code numbers?

Toll-free numbers and short codes don't use 10DLC; they have their own registration process with the provider, which the page's A2P explanation mentions.

### Is the receptionist liable for a lost job if it answers wrong?

The contract template caps the provider's total liability at what you paid in the previous 3 months, and neither side is liable for lost profits. You are responsible for what you approve in your business file.

### Where is the receptionist service run from and in what time zone?

From the Dominican Republic (UTC-4), by Jeremy López of Jeiperd Solutions, with contact by email or a 15-minute booked call.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [WhatsApp + SMS receptionist · Essential setup · 50% deposit · US$300](https://www.creem.io/payment/prod_7El6KxByhjQDJVsqvFl6rz)
- [WhatsApp + SMS receptionist · Complete setup · 50% deposit · US$600](https://www.creem.io/payment/prod_41aaurTKqS3TxToE3nGW6A)
- [WhatsApp + SMS receptionist · Essential monthly · US$199/month](https://www.creem.io/payment/prod_4sAGvtivXAepF6It924LmL)
- [WhatsApp + SMS receptionist · Complete monthly · US$299/month](https://www.creem.io/payment/prod_3Irc6V2qlXGF9KMuTRjDoM)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
