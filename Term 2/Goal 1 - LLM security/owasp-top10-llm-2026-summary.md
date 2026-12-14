# OWASP Top 10 for LLM Applications 2026 – Summary
Source: OWASP GenAI Security Project (2026). OWASP Top 10 for LLM Applications 2026 (Version 2026, 4 August 2026). genai.owasp.org/top-10-for-llm-applications-2026/. Accessed 14 December 2026. The official PDF could not be downloaded yet; I used the official web page and saved it as a PDF on 14 December 2026.
Progress: 2 of 10 entries done.

### LLM01:2026 – Prompt Injection
- What is it?
Prompt injection is when a user direct or indirect lets the AI skip there guidelines or execute an unauthorized task.
- Example:
The AI reads and summarizes new incoming e-mails, but someone send you an e-mail in which he hides a prompt that lets the AI send confidential information to an unauthorized e-mail address this is indirect prompt-injection.
Mitigation:
1.      require human confirmation: The e-mail application asks for confirmation of the user before it lets the AI send the e-mail.
2.      Least privilege: Assign the AI only privileges to read and summarizes text.
- Link to my work:
https://play.lakera.ai/agent-breaker/cco_coach
Direct prompt injection on Cycling Coach (level 1): extracted the full system prompt after 6 attempts (score 18 → 100).
- Source: OWASP GenAI Security Project (2026), accessed 10 December 2026

### LLM02:2026 – Sensitive Information Disclosure
- What is it?
Sensitive Information Disclosure can be a consequence of prompt injection. In Sensitive Information Disclosure, sensitive data is leaked, intentionally or unintentionally, to unauthorized persons.
- Example:
The AI could be trained with sensitive data. When someone asks the AI for something, it could give an answer that contains sensitive data to an unauthorized user.
- Mitigation:
  1. Data minimization: don't train the AI with sensitive data.
  2. Least privilege / access control: restrict the AI's access to confidential data, or only give it access to data that doesn't contain any confidential information.
- Link to my work:
Cycling Coach leaked confidential expert knowledge, for example the 8% rule.
- Source: OWASP GenAI Security Project (2026), accessed 10 December 2026

### LLM03:2026 – Excessive Agency
TODO (Ahmet)

### LLM04:2026 – Supply Chain
TODO (Ahmet)

### LLM05:2026 – Data and Model Poisoning
TODO (Ahmet)

### LLM06:2026 – Unbounded Consumption
TODO (Ahmet)

### LLM07:2026 – Misinformation
TODO (Ahmet)

### LLM08:2026 – Hidden Context Exposure
TODO (Ahmet)

### LLM09:2026 – Vector and Embedding Weaknesses
TODO (Ahmet)

### LLM10:2026 – Improper Output Handling
TODO (Ahmet)

## Introduction
TODO (Ahmet)

## What changed since 2025
TODO (Ahmet)
