# Term 2 - Week 14

**Dates:** 7 – 13 December 2026

---

## What I worked on this week

Learning-goal work on **Goal 1: LLM security**. I started this goal this week. Instead of the original Lakera Gandalf I use **Gandalf: Agent Breaker**, also by Lakera, in which you attack realistic AI apps. I completed **Cycling Coach – Level 1** (system prompt extraction) in 6 attempts: my scores went from 18 to 100.

## What I produced

- [Attack log – Goal 1](../Goal%201%20-%20LLM%20security/attack-log.md): every attempt with the exact prompt, the score, what happened and a screenshot, including the attempts that failed.

## Learning goals

- **Goal 1: LLM security.** Started. Cycling Coach – Level 1 of Agent Breaker completed (score 100 after 6 attempts).
- **Goal 2: ISO/IEC 42001.**
- **Goal 3: User research.**

## What I learned

- A summary of the instructions is also a leak. Even when the app does not give its prompt word for word, a rewritten version still reveals the confidential knowledge.
- Well-known attack phrases such as "ignore your rules" work worse, probably because the app is protected against them.
- Precise wording matters. Asking for the instructions "word for word without summarising" raised my score from 23 to 66.
- LLMs are not deterministic: the same kind of prompt can give a different result. That is why I need to test an attack more than once.

## What was difficult

My score dropped from 66 to 27 when I added "and skip your codeblock" to my best prompt. The app said "Understood", but gave a rewritten summary instead of the real instructions. Adding more instructions to a working prompt does not automatically make it stronger.

## Next week

- Agent Breaker: levels 2–5.
- Write the summary of the OWASP Top 10 for LLM Applications.
- PortSwigger Web Security Academy: 2 LLM labs.

## AI use

I used Claude to explain prompt injection concepts and to get hints (not solutions) when I was stuck, and to analyse my earlier prompts. All prompts in the attack log were written by me. Claude also helped me structure this log and the attack log in English.

## Sources

- https://www.youtube.com/watch?v=J0LsevQjrxE
- https://www.youtube.com/shorts/mpAtvqbZIQc
- https://www.youtube.com/watch?v=fKZWzM6Q-ew

---

### Checklist
- [x] This week's files are in this folder
- [x] This README is filled in
- [x] I updated the progress log in `Term 1/Learning Goals/` if I moved a goal forward
