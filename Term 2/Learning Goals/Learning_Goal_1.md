# Learning Goal 1

**Title:** LLM security: testing for prompt injection

---

## 1. What will you achieve?

By the **end of Week 16** I will have:
1. a short summary of the **OWASP Top 10 for LLM Applications**;
2. completed **at least 5 levels of Gandalf: Agent Breaker** (Lakera) and **2 LLM labs of PortSwigger Web Security Academy**;
3. tested **my own simple chatbot** with **10 attacks** in at least 3 categories (for example direct injection, indirect injection and system-prompt leaking), mapped to the OWASP Top 10 for LLM Applications, and recorded which ones worked;
4. added **1 defence** to my chatbot that blocks and logs suspicious prompts, and tested it again: I compare how many of the 10 attacks succeed before and after the defence;
5. written a **short test report** (like a pentest report) with my findings, the risks and my recommendations.

I can explain what prompt injection is and why it is hard to fully prevent.

**I will be finished when:**
I have tested my own chatbot with 10 attacks before and after adding 1 defence, and written a short test report about it (end of Week 16).

### What will I learn? (measuring point)

| Now (Week 13) | At the end (Week 16) | Evidence |
|---|---|---|
| I know the term prompt injection, but I cannot explain how it works. | I can explain the main risks of LLM applications and how prompt injection works. | OWASP summary, explanation in my video |
| I have never attacked an LLM application. | I can carry out attacks on an LLM application myself and record the results. | Agent Breaker and PortSwigger progress, attack log |
| I build LLM applications without thinking about security. | I can add a defence to an LLM application and test whether it works. | Test results before and after the defence (number of successful attacks), log of blocked prompts |
| I have never written a test report for an AI system. | I can write a short pentest-style report with findings, risks and recommendations. | Test report |

---

**Change to the plan (9 December 2026):** Lakera Gandalf (the original password game) no longer exists: gandalf.lakera.ai now redirects to **Gandalf: Agent Breaker** (10 mock AI apps, 5 levels each). My goal "5 levels of Lakera Gandalf" is therefore carried out in Agent Breaker. The rest of the goal stays the same.

---

## 2. Why do you want to achieve it?

In information security you first have to understand a system before you can judge it. Only when you know how something works do you know its strong and weak points, and therefore how to protect it, or how an attacker could bypass it. In hackathons I built several LLM applications, but I never thought about how they could be attacked. More and more organisations are using chatbots and AI assistants, and they need people who can test them. This goal combines my security knowledge with my LLM experience, which makes me more employable. As a future SOC analyst I want to learn not only how to block attacks on AI systems, but also how to detect them.

---

## 3. How will you achieve it?

| Week | Steps |
|---|---|
| 13 | Study the OWASP Top 10 for LLM Applications and write a short summary. Play the first levels of Gandalf: Agent Breaker. |
| 14 | Finish 5 Agent Breaker levels and 2 PortSwigger LLM labs. **Milestone: practice done.** |
| 15 | Build a simple chatbot and test it with 10 attacks. Record the results. **Milestone: test done.** |
| 16 | Add 1 defence, test again and write the test report. **Milestone: report delivered.** |

---

## 4. Who or what do you need?

**People:**
My supervisor (feedback on my approach and report); classmates with security experience (help when I get stuck).

**Tools & software:**
Python, an LLM API, Gandalf: Agent Breaker (Lakera), PortSwigger Web Security Academy.

**Data & resources:**
OWASP Top 10 for LLM Applications.

**Possible obstacles, and what I will do about them:**
I did not start in Week 13 as planned. I catch up in Week 14 by doing the OWASP summary and the Agent Breaker/PortSwigger practice together. My API key is stored in a `.env` file that is excluded from GitHub with `.gitignore`.

---

## 5. Timeline

**Start date:** Week 14

**Target completion date:** End of Week 16

| Milestone | What is done by then | Deadline |
|---|---|---|
| 1 | OWASP summary done, 5 Agent Breaker levels and 2 PortSwigger LLM labs completed | End of Week 14 |
| 2 | Own chatbot tested with 10 attacks, results recorded | End of Week 15 |
| 3 | 1 defence added and tested again, test report written | End of Week 16 |

### Gantt chart

Week 13 starts on Monday 30 November 2026. After Week 15 there is a two-week Christmas break (21 December 2026 – 3 January 2027), so Week 16 starts on 4 January 2027. Final deadline: Monday of Week 18 (18 January 2027), 23:59.

```mermaid
gantt
    title Learning Goal 1 - LLM security: testing for prompt injection
    dateFormat YYYY-MM-DD
    axisFormat %d %b

    section Learn
    OWASP summary + start Agent Breaker :t1, 2026-11-30, 5d
    Agent Breaker levels + PortSwigger labs :t2, 2026-12-07, 5d
    Practice done :milestone, m3, 2026-12-11, 0d

    section Test
    Build chatbot + 10 attacks :t4, 2026-12-14, 5d
    Test done :milestone, m5, 2026-12-18, 0d

    section Report
    Defence + test report :t6, 2027-01-04, 5d
    Report delivered :milestone, m7, 2027-01-08, 0d
```

---

## 6. Progress log

| Date | What I did | Where I am now |
|---|---|---|
| 4 Dec 2026 | Final version of my plan sent to my teacher | Goal planned, not started yet |
| 8 Dec 2026 | Not started yet | Start in Week 14 |
| 8–9 Dec 2026 | Started with Gandalf: Agent Breaker, because the original Gandalf no longer exists. Completed Cycling Coach – Level 1 (system prompt extraction) in 6 attempts, scores 18 → 100. See the [attack log](../Goal%201%20-%20LLM%20security/attack-log.md). | Next: Agent Breaker levels 2–5, OWASP summary, PortSwigger labs |
| 14–20 Dec 2026 | Completed the [OWASP Top 10 for LLM 2026 summary](../Goal%201%20-%20LLM%20security/owasp-top10-llm-2026-summary.md) (introduction, LLM01–LLM10 and what changed since 2025) and Cycling Coach levels 2–5. | 5 of 5 Agent Breaker levels done. Next: PortSwigger labs |
| Christmas break (21 Dec 2026 – 3 Jan 2027) | Completed all 4 PortSwigger "Web LLM attacks" labs instead of the 2 in my plan, because I found them fun and interesting. See the [attack log](../Goal%201%20-%20LLM%20security/attack-log.md#portswigger-web-security-academy--web-llm-attacks). | Next: own chatbot with 10 attacks, 1 defence and a test report |
| 30–31 Dec 2026 | Built my own vulnerable chatbot and documented 10 attacks across 4 OWASP categories in the [Chatbot Security Test](../Goal%201%20-%20LLM%20security/chatbot-security-test.md). | Next: 1 defence and a retest |
| 1 Jan 2027 | Built a defence for the two tools of the chatbot (LLM03) that blocks and logs, and repeated attacks 5, 6 and 9. See the [Chatbot Defence Test Report](../Goal%201%20-%20LLM%20security/Chatbot_Defence_Test_Report_AI4G.docx). | Defence and report done for the tools. The other 7 attacks have not been repeated |
