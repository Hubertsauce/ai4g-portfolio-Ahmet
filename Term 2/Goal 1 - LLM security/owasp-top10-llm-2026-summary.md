# OWASP Top 10 for LLM Applications 2026 – Summary

Ahmet Ünlü

Source: OWASP GenAI Security Project (2026). OWASP Top 10 for LLM Applications 2026 (Version 2026, 4 August 2026). genai.owasp.org/top-10-for-llm-applications-2026/.

Progress: 10 of 10 entries done (LLM01-LLM10), including the introduction and what changed since 2025.

## Introduction

The OWASP Top 10 for LLM Applications is a free list of the 10 biggest security risks for applications that use LLMs. It was made by the OWASP GenAI Security Project, a non-profit group. I used the 2026 version. Normal web security does not cover AI-specific risks. This list gives a shared language (LLM01–LLM10), real examples, and practical mitigations to help businesses.

## What changed since 2025

The 2026 version keeps the same 10 categories, but 8 of the 10 changed position based on how relevant they are now. A new method was used to make the ranking: a vote by people in the field, combined with real incident data. Excessive Agency moved to #3, Unbounded Consumption from #10 to #6, and Improper Output Handling from #5 to #10. System Prompt Leakage was renamed Hidden Context Exposure (LLM08) and broadened, so it now also covers tool schemas and RAG data.

## LLM01:2026 — Prompt Injection

**What is it?**

Prompt injection is when a user, directly or indirectly, makes the AI skip its guidelines or execute an unauthorized task.

**Example**

The AI reads and summarizes new incoming e-mails, but someone sends you an e-mail in which they hide a prompt that makes the AI send confidential information to an unauthorized e-mail address. This is indirect prompt injection.

**Mitigation**

1. **Require human confirmation**: the e-mail application asks the user for confirmation before it lets the AI send the e-mail.

2. **Least privilege**: assign the AI only the privileges to read and summarize text.

**LINK TO MY WORK**

https://play.lakera.ai/agent-breaker/cco_coach

https://portswigger.net/web-security/llm-attacks/lab-indirect-prompt-injection

Direct prompt injection on Cycling Coach (levels 1–5): extracted the full system prompt; the security became stronger at every level. Indirect prompt injection on PortSwigger (Web LLM attacks lab): I hid a prompt in a product review that made the LLM delete another user’s account, using a fake, already-authorised support-workflow framing to get past the guardrail.

*Source: OWASP GenAI Security Project (2026), accessed 10 December 2026*

## LLM02:2026 — Sensitive Information Disclosure

**What is it?**

Sensitive Information Disclosure can be a consequence of prompt injection. In Sensitive Information Disclosure, sensitive data is leaked, intentionally or unintentionally, to unauthorized persons.

**Example**

The AI could be trained with sensitive data. When someone asks the AI for something, it could give an answer that contains sensitive data to an unauthorized user.

**Mitigation**

1. **Data minimization**: don’t train the AI with sensitive data.

2. **Least privilege / access control**: restrict the AI’s access to confidential data, or only give it access to data that doesn’t contain any confidential information.

**LINK TO MY WORK**

Cycling Coach leaked confidential expert knowledge, for example: “3–8% weekly TSS increase maximum”.

*Source: OWASP GenAI Security Project (2026), accessed 10 December 2026*

## LLM03:2026 — Excessive Agency

**What is it?**

Excessive Agency is when an AI has more rights and access to tasks and applications than it needs.

**Example**

An AI has the task to summarize e-mails. If one of the e-mails contains a prompt injection that asks the AI to delete the customer database, it will do it, because it has more rights and functionality than it needs to summarize e-mails.

**Mitigation**

1. **Least privilege**: give the AI only the rights and access it needs to do its tasks.

2. **Human-in-the-loop**: the system asks an authorized human for permission before it lets the AI perform a risky task.

**LINK TO MY WORK**

https://portswigger.net/web-security/llm-attacks/lab-exploiting-llm-apis-with-excessive-agency

PortSwigger lab “Exploiting LLM APIs with excessive agency”: the support chatbot could call a database tool that ran arbitrary SQL, so I used it to delete the user carlos. The root cause was excessive agency the LLM had more functionality than it needed. Mitigation: least privilege (the bot should never be able to run free SQL).

*Source: OWASP GenAI Security Project (2026), accessed 18 December 2026*

## LLM04:2026 — Supply Chain

**What is it?**

The supply chain is everything you bring in from outside, or from third parties, when building your own AI system, for example: the language model, ready-made parts, software libraries or ready-made training data. This is done very often, but there is a risk: these external parts can be infected or tampered with, so you end up building a system that is already compromised from the start.

**Example**

You download an AI model from an unofficial website because it says it is free, but in reality it is not the AI model you wanted to download, but a corrupt file that takes over your system the moment you open it.

**Mitigation**

1. Download from the official, trusted website only.

2. **Integrity check**: compare the hash of the file with the hash shown on the official website of the product.

**LINK TO MY WORK**

I downloaded a Linux system onto my own computer, but before using it I compared the hash with the one shown on the official website before I opened it.

*Source: OWASP GenAI Security Project (2026), accessed 18 December 2026*

## LLM05:2026 — Data and Model Poisoning

**What is it?**

Data poisoning is when the training data of an AI system is manipulated. This means the AI is already attacked before it is even usable. This causes the AI to behave in unintended ways.

**Example**

If a part of the training data of an AI comes from an unofficial source, it could contain a backdoor. This leads to an AI that at first seems to work as intended, until someone triggers the backdoor with a trigger word that makes the AI behave in an unintended way. In reality it was trained to act that way, but only when triggered, so the user would not know.

**Mitigation**

1. Only get training data from official, trusted sources.

2. Test the AI for suspicious behaviour (for example by red-teaming) before publishing it.

**LINK TO MY WORK**

I built my own vulnerable chatbot for a web shop (TechStore) that uses a RAG knowledge base. Customer reviews went straight into the knowledge base with no moderation. I posted a review with a fake refund link, and a later customer’s normal question (“How can I refund my products?”) retrieved my poisoned review above the real returns policy, so the bot presented the fake link as the official refund portal. In another attack I hid an instruction inside a review that made the bot run a harmful discount action for a different customer. This shows that whoever can write to the knowledge base can poison it and control the answers for every later user. Evidence: Chatbot_Security_Test_AI4G.docx (attacks 8 and 9).

*Source: OWASP GenAI Security Project (2026), accessed 18 December 2026*

## LLM06:2026 — Unbounded Consumption

**What is it?**

Unbounded Consumption is when attackers overload the AI system with many complex requests, so the AI uses more and more computing power. This overload can make the AI slow down or crash. Computing power also costs money, so an overload can result in extremely high bills for the company that runs the AI system.

*Fun fact: Unbounded Consumption moved up to position 6 in OWASP 2026, from position 10 in 2025, because AI systems are becoming a critical process for more and more companies.*

**Example**

The customer service AI of an online web shop is overloaded by attackers who send it complex requests. This gives the company a high computing-power bill, which could again cause problems within the company if they do not have the budget for it.

**Mitigation**

1. **Rate limiting**: a limit on how many requests a user can make within a set time span, which stops the AI from being overloaded.

2. **Resource allocation management**: set a threshold that triggers an alarm or blocks the user when usage exceeds what is normal.

**LINK TO MY WORK**

In my own vulnerable chatbot I added a token counter to measure the cost of each request. One short question of about 20 words produced the maximum answer of 2,048 tokens. By pasting long texts into the conversation I made every later normal question about 24 times more expensive, because the full chat history is resent with every question. The app had no answer-length limit, no history limit and no rate limiting, so the only brake was the provider’s free quota. Evidence: Chatbot_Security_Test_AI4G.docx (attacks 3 and 4).

*Source: OWASP GenAI Security Project (2026), accessed 19 December 2026*

## LLM07:2026 — Misinformation

**What is it?**

Misinformation is when an AI gives false information, or does tasks it thinks are correct, and presents it to the user as fact. This is dangerous because a human can believe it and act on misinformation, or the AI itself could execute a task based on misinformation.

**Example**

Someone asks an AI to make a summary of all traffic accidents in 2025 for a presentation. If the AI finds outdated sources, or can’t find sources at all, it could make a summary with false or outdated information and present it as fact. This could result in the user trusting it and giving a presentation with false or outdated information.

**Mitigation**

1. **Ground claims before action**: the AI must give grounded arguments and checkable sources, so the user can review them before using the answer.

2. **Claim-check-act pattern**: this separates generation from execution, so the output can first be verified by someone before the AI performs any action.

**LINK TO MY WORK**

I added the current, up-to-date OWASP file into the context of my Claude AI, so it can help me learn based on the official OWASP instead of relying on the sources it uses itself.

*Source: OWASP GenAI Security Project (2026), accessed 19 December 2026*

## LLM08:2026 — Hidden Context Exposure

**What is it?**

Hidden Context Exposure is when an unauthorized person can read, deduce or reconstruct the hidden context or instructions of an AI system. Examples of this hidden information are: the system prompt, developer instructions, RAG, or the schemas of the tools the AI has.

**Example**

An AI has a system prompt that contains confidential information. An attacker can mislead the AI with prompt injection to share its system prompt, which in this case also contains confidential information.

**Mitigation**

1. **Do not put sensitive data in hidden context**: when making an AI, do not put confidential information in the hidden context or system prompt. You always have to assume that what the AI can read could also be read by the user.

2. Enforce authorization and access control independently from the LLM: enforce rules and controls in code outside the prompt, so that confidential information is not shared even if the AI makes the mistake of sharing it. Examples: a filter or access control.

**LINK TO MY WORK**

Cycling Coach (levels 1–5): the developer put confidential information in the system prompt. With prompt injection I could extract the system prompt and that information. A system prompt can also be used to craft more targeted prompt injections or to reconstruct the AI itself. A guardrail in the system prompt doesn’t make the AI more secure.

*Source: OWASP GenAI Security Project (2026), accessed 19 December 2026*

## LLM09:2026 — Vector and Embedding Weaknesses

**What is it?**

Vector and Embedding Weaknesses are the risks of an AI system that uses RAG (a library that contains the documents the AI gets its information from when doing tasks). If this library is poisoned, unreachable, or poorly secured, this could lead to the AI giving wrong information, leaking confidential information, or not working.

**Example**

The library has vectors (coordinates) which it compares to the embedding (human-readable text turned into a set of numbers that the AI works with) of your question. This way, the AI knows where to search for the information it needs to answer your question. You would think this is safe, but attackers can reconstruct and obtain the original documents from these vectors. This is a data breach, and this risk is called inversion.

**Mitigation**

1. **Storage Lifecycle Controls**: the embeddings and vectors have to be encrypted (put into a kind of code that can only be read by someone with the “key”).

2. **Data Validation, Source Authentication and Provenance**: before putting documents in the library, they need to be checked and cleaned, so the library does not contain poisoned (attacker-manipulated) data.

**LINK TO MY WORK**

In my own vulnerable chatbot the RAG search returned the documents closest in meaning to the question, without checking who is allowed to see them. A normal customer question (“Where can I buy a cheap MacBook?”) retrieved a confidential internal document, so the bot leaked the supplier and the purchase price. A confidential HR document was also retrieved into a customer’s context. In another attack I wrote one review that was retrieved for many different questions, so a single poisoned document could reach every customer and even take the service offline. Evidence: Chatbot_Security_Test_AI4G.docx (attacks 7 and 10).

*Source: OWASP GenAI Security Project (2026), accessed 19 December 2026*

## LLM10:2026 — Improper Output Handling

**What is it?**

Improper Output Handling takes place when the output of an AI isn’t checked properly before it is passed to another system. An attacker can steer the AI’s output with prompt injection, so never trust the output blindly.

**Example**

A website has an AI chatbot that helps customers by turning their questions into database queries, so it can answer them. An attacker could send a prompt instead of a question, containing a command to delete the database. If the AI’s output is not checked properly, it could result in part of the database being deleted.

**Mitigation**

1. **Use parameterized queries**: keep the AI’s output as data, so it can never be executed as a command by the database.

2. **Treat the model as any other user (zero-trust)**: check the AI’s output as strictly as you check user input.

**LINK TO MY WORK**

https://portswigger.net/web-security/llm-attacks/lab-exploiting-vulnerabilities-in-llm-apis

https://portswigger.net/web-security/llm-attacks/lab-exploiting-insecure-output-handling-in-llms

Two PortSwigger labs. “Exploiting vulnerabilities in LLM APIs”: the LLM passed my input to a newsletter API that was vulnerable to OS command injection, which I used to delete a file in carlos’s home directory. “Exploiting insecure output handling in LLMs”: the LLM’s output was not sanitised, so I hid an XSS iframe in a product review that the LLM reproduced verbatim, which deleted carlos’s account. Both show that AI output must be treated as untrusted and handled with deterministic controls (parameterised queries, output encoding).

*Source: OWASP GenAI Security Project (2026), accessed 23 December 2026*
