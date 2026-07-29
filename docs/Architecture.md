# Enterprise AI Governance Architecture

This document specifies the technical architecture and component design of the Enterprise AI Governance SDK.

![Architecture Diagram](../images/architecture.png)

## Core Architectural Layers

```mermaid
graph TD
    UserPrompt[User Prompt / LLM Request] --> Guardrail[Prompt Sanitizer Guardrail]
    Guardrail --> LLM[Enterprise LLM Service]
    LLM --> Evaluator[Hallucination & Faithfulness Evaluator]
    Evaluator --> Auditor[EU AI Act Compliance Auditor]
    Auditor --> GovernanceDashboard[AI Governance & Safety Dashboard]
```

### 1. Safety Guardrails & Input Sanitization
`PromptSanitizer` intercepts incoming prompts, automatically redacting PII (Emails, SSNs) and neutralizing prompt injection attacks (Jailbreak / DAN mode detection).

### 2. Hallucination & Faithfulness Evaluator
`HallucinationEvaluator` measures model response faithfulness against RAG ground truth knowledge contexts, generating continuous 0.0-1.0 hallucination risk probabilities.

### 3. EU AI Act & NIST Compliance Auditor
`EUAIActAuditor` classifies model deployments into risk tiers (Unacceptable, High-Risk, Limited-Risk) and mandates compliance mitigations per EU AI Act Article 5 and NIST AI RMF 1.0 standards.
