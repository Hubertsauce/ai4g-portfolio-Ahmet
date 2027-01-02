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

I learned more about direct and indirect prompt injections with the PortSwigger labs. Some examples:
1. How to map out the attack surface by finding out which APIs and functions an LLM has.
2. How to do indirect prompt injection by manipulating reviews of articles.
3. How to bypass basic LLM security.

I also learned a lot about ISO 42001 and the similarities / coupling with the EU AI Act and ISO 27001. You can read about my findings in [iso-42001-summary.md](../Goal%202%20-%20ISO%2042001/iso-42001-summary.md). I will give some small examples here:
1. ISO 42001 can help the organization prepare for the EU AI Act, but does not make the organization fully compliant.
2. The structures of ISO 42001 and ISO 27001 are mostly similar, but they both have a different focus, and ISO 42001 has a few extra clauses.

I learned how to set up my own chatbot. You can read everything I did in the [chatbot directory](../Goal%201%20-%20LLM%20security/chatbot/) under Goal 1 - LLM security:
1. I used a lot of attacks and information that I learned in the PortSwigger labs.
2. Everybody can set up an AI chatbot, but securing it is the important part that most people neglect.
3. An AI can act in unintended ways really fast if it isn't trained and secured properly.

## What was difficult

I had some struggles with the PortSwigger labs:
1. At first it was not really hard, which is the reason why I decided to do all 4, but the other levels got a lot harder.
2. In some cases it was hard to understand why something does or does not work.
3. You don't get many hints, so it is harder to find what you are looking for if you don't even know what you are looking for.
4. I looked for examples of other people doing it; some used another way to solve it than the answer guide on the website. My basic technical knowledge in this speciality also made it hard to understand what they were doing.

The struggles I had with ISO 42001:
1. ISO 42001 on NEN Connect was in English, which sometimes made it hard to understand.
2. Sometimes it looked like the instructions of a clause were the same as in another clause, but they were in another context or the next step.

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
- [x] This README is filled in
- [x] I updated the progress log in `Term 2/Learning Goals/` if I moved a goal forward
