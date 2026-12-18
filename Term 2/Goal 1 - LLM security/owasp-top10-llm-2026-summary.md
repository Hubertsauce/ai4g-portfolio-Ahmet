# OWASP Top 10 for LLM Applications 2026 – Summary
Source: OWASP GenAI Security Project (2026). OWASP Top 10 for LLM Applications 2026 (Version 2026, 4 August 2026). genai.owasp.org/top-10-for-llm-applications-2026/. Accessed 14 December 2026. The official PDF could not be downloaded yet; I used the official web page and saved it as a PDF on 14 December 2026.
Progress: 5 of 10 entries done (LLM01-LLM05). LLM06-LLM10 to follow.

### LLM01:2026 – Prompt Injection
- What is it?
Prompt injection is when a user direct or indirect lets the AI skip there guidelines or execute an unauthorized task.
- Example:
The AI reads and summarizes new incoming e-mails, but someone send you an e-mail in which he hides a prompt that lets the AI send confidential information to an unauthorized e-mail address this is indirect prompt-injection.
Mitigation:
1. require human confirmation: The e-mail application asks for confirmation of the user before it lets the AI send the e-mail.
2. Least privilege: Assign the AI only privileges to read and summarizes text.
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
- What is it?
When an AI has more rights and access to tasks and applications than it needs.
- Example:
An AI has the task to summarize e-mails. If one of the e-mails contains a prompt injection that asks the AI to delete the customer database, it will do it, because it has more rights and functionality than it needs to summarize e-mails.
- Mitigation:
  1. Least privilege: give the AI only the rights and access it needs to do its tasks.
  2. Human-in-the-loop: the system asks an authorized human for permission before it lets the AI perform a risky task.
- Link to my work: Planned: CorpConnect
- Source: OWASP GenAI Security Project (2026), accessed 18-12-2026

### LLM04:2026 – Supply Chain
- What is it?
The supply chain is everything you bring in from outside, or from third parties, when building your own AI system, for example: the language model, ready-made parts, software libraries or ready-made training data. This is done very often, but there is a risk: these external parts can be infected or tampered with, so you end up building a system that is already compromised from the start.
- Example:
You download an AI model from an unofficial website because it says it is free, but in reality it is not the AI model you wanted to download, but a corrupt file that takes over your system the moment you open it.
- Mitigation:
  1. Download from the official, trusted website only.
  2. Integrity check: compare the hash of the file with the hash shown on the official website of the product.
- Link to my work: I downloaded a Linux system onto my own computer, but before using it I compared the hash with the one shown on the official website before I opened it.
- Source: OWASP GenAI Security Project (2026), accessed 18-12-2026

### LLM05:2026 – Data and Model Poisoning
- What is it?
Data poisoning is when the training data of an AI system is manipulated. This means the AI is already attacked before it is even usable. This causes the AI to behave in unintended ways.
- Example:
If a part of the training data of an AI comes from an unofficial source, it could contain a backdoor. This leads to an AI that at first seems to work as intended, until someone triggers the backdoor with a trigger word that makes the AI behave in an unintended way. In reality it was trained to act that way, but only when triggered, so the user would not know.
- Mitigation:
  1. Only get training data from official, trusted sources.
  2. Test the AI for suspicious behaviour (for example by red-teaming) before publishing it.
- Link to my work: TODO (Ahmet): I may add a stronger example from my own work later and will come back to this.
- Source: OWASP GenAI Security Project (2026), accessed 18-12-2026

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
