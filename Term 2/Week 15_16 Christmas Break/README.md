# Term 2 - Christmas break (between Week 15 and Week 16)

**Dates:** 21 December 2026 – 3 January 2027

---

## What I worked on this week

- **Goal 1: LLM security.** This week I built my own intentionally vulnerable chatbot (Python + Groq) and ran 10 attacks against it across 4 OWASP categories: prompt injection and information disclosure (LLM01/02/08), unbounded consumption (LLM06), excessive agency (LLM03), and RAG data poisoning and vector weaknesses (LLM05/09). I documented every attack with evidence in Chatbot_Security_Test_AI4G.docx and linked the results into my OWASP summary.
- **Goal 1: LLM security.** On 1 January I built a defence for the two tools of my chatbot (LLM03, Excessive Agency). It blocks and logs: a customer can only open or change their own order, a discount must be between 0% and 20%, and only one discount per order is possible in a session. I repeated attacks 5, 6 and 9 and tested the functions directly without the AI. The results and residual risks are in Chatbot_Defence_Test_Report_AI4G.docx.
- **Goal 1: LLM security.** Completed all 4 PortSwigger "Web LLM attacks" labs (my plan required 2): Exploiting LLM APIs with excessive agency, Exploiting vulnerabilities in LLM APIs, Indirect prompt injection, and Exploiting insecure output handling in LLMs. I chose to do all 4 labs instead of the 2 in my individual learning-goal plan, because I found them fun and interesting. To prepare, I watched explanatory YouTube videos and read several pages on the PortSwigger website about relevant prompt injection attacks.
- **Goal 2: ISO/IEC 42001.** Completed the deliverable for goal 2:
  - a summary of ISO/IEC 42001, clauses 4 to 10;
  - a comparison table between ISO/IEC 27001 and ISO/IEC 42001;
  - the link between ISO/IEC 42001 and the EU AI Act (roles, how ISO 42001 helps and where it stops, and the fundamental rights impact assessment);
  - a start checklist with 19 questions, each linked to the clause it comes from (appendix).

## What I produced

- [Attack log – PortSwigger Web LLM attacks](../Goal%201%20-%20LLM%20security/attack-log.md#portswigger-web-security-academy--web-llm-attacks): per lab what I did and which OWASP risk it relates to.
- [Chatbot Security Test](../Goal%201%20-%20LLM%20security/chatbot-security-test.md): 10 attacks on my own vulnerable chatbot across 4 OWASP categories, with evidence and my reflection.
- [Chatbot Defence Test Report](../Goal%201%20-%20LLM%20security/Chatbot_Defence_Test_Report_AI4G.docx): the defence, the results before and after, and the residual risks.
- [Vulnerable demo chatbot (TechStore)](../Goal%201%20-%20LLM%20security/chatbot/): the source code used for the security test, and the defended version (`chatbot_defended.py`) with its test script and log.
- [ISO/IEC 42001 – Summary](../Goal%202%20-%20ISO%2042001/iso-42001-summary.md): summary of clauses 4–10, comparison with ISO/IEC 27001, EU AI Act link and start checklist.

## Learning goals

- **Goal 1: LLM security.** All 4 PortSwigger "Web LLM attacks" labs done (planned: 2; I chose to do all 4 because I found them fun and interesting). Own chatbot tested with 10 attacks. Defence built for the two tools; attacks 5, 6 and 9 repeated.
- **Goal 2: ISO/IEC 42001.** Summary (clauses 4–10), comparison table with ISO/IEC 27001, EU AI Act link and start checklist (19 questions) done.
- **Goal 3: User research.**

## What I learned

I learned more about direct and indirect prompt injections with portswigger labs, some examples:
1. How to map out the attack surface by finding out which API's and functions an LLM has.
2. How to do indirect prompt injection by manipulating reviews of article's.
3. How to avoid basic LLM security.

I learned also allot about the ISO 42001 and the similarities / coupling with the EU AI ACt and ISO 27001. You can read about my findings in the iso-42001.md. I will give some small examples here:
1. ISO 42001 can help the organization prepare for the EU AI ACT but does not make the organization totally compliand.
2. The structure of ISO 42001 and ISO 27001 are mostly similair, but they bost have different focus and the ISO 42001 has a few extra clause's.

I learned that how to setup my own chatbot. You can read all things I did in the chatbot directory under Goal 1 - LLM security
1. I used a lot of attacks and information that I learned in the portswigger labs.
2. That everybody can setup an AI chatbot but that securing it is the important part that most people neglect.
3. An AI is can act unintended realy fast if it isn't trained and secured properlt.

## What was difficult

I had some struggles with the portswigger:
1. At first it was not really hard that is the reason why decided to all 4, but the other levels it got a lot harder.
2. In some cases was it hard to understand why something does or does not work.
3. You get not many hints, so it makes it harder to find what you are looking for if you dont even know what you are looking for.
4. I looked for examples of other people doing it, some used an other way to solve it then the answer guide on the website. My basic technical knowledge in this speciality made it also to understand what they were doing.

The struggles I had with the ISO 42001
1. The ISO 42001 on NEN-connect was in english, that made it sometimes hard to understand.
2. Sometimes it looked like that the instructions a clause provided was the same as in an other clause, but it was in an other context or the next step.

## AI use

See [AI use](../AI%20use.md) for where and how I used AI, per learning goal.

## Sources

**Goal 1 – PortSwigger labs**
- https://youtu.be/sHs8OZEFrAc
- https://youtu.be/wGO2GImhMyM
- https://youtu.be/ZySEV5SwTTE
- https://portswigger.net/web-security/os-command-injection
- https://portswigger.net/web-security/cross-site-scripting

**Goal 2 – ISO/IEC 42001: official / primary sources**
- European Union. Regulation (EU) 2024/1689 (EU AI Act). EUR-Lex: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- ISO/IEC 42001:2023, Information technology – Artificial intelligence – Management system: https://www.iso.org/standard/81230.html
- NEN-EN-ISO/IEC 42001:2026 en (Dutch adoption of ISO/IEC 42001:2023), accessed via NEN Connect (school licence). The text of the standard is not copied; it is only referenced.
- European Commission. Understanding standardisation in the AI Act (harmonised standards and presumption of conformity, Article 40): https://digital-strategy.ec.europa.eu/en/faqs/understanding-standardisation-ai-act
- European Commission. Digital Package FAQ (Digital Omnibus: adopted 8 July 2026, in force 27 July 2026): https://digital-strategy.ec.europa.eu/en/faqs/digital-package
- European Commission, Official Journal. Implementing Decision (EU) 2026/2274 (EN 18286, presumption of conformity under the AI Act).

**AI Act article references**
- Article 27 (fundamental rights impact assessment): https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-27

**Secondary**
- Gibson Dunn. EU AI Act Omnibus Agreement (high-risk obligations for stand-alone Annex III systems postponed to 2 December 2027).

---

### Checklist
- [ ] This week's files are in this folder
- [ ] This README is filled in
- [ ] I updated the progress log in `Term 2/Learning Goals/` if I moved a goal forward
