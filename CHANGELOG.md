# Changelog

All notable changes to the **Enterprise AI Governance** platform are documented in this file.

## [1.0.0] - 2026-07-29

### Added
- Enterprise Prompt Sanitizer & PII Redaction Guardrail (`src/ai_governance/guardrails/input_sanitizer.py`).
- LLM Hallucination & Response Faithfulness Evaluator (`src/ai_governance/evaluators/hallucination_detector.py`).
- EU AI Act Risk Tier & NIST AI RMF Compliance Auditor (`src/ai_governance/compliance/eu_ai_act_checker.py`).
- Modular OpenTofu / Terraform IaC blueprints (`terraform/modules/`).
- Kubernetes Kustomize base and environment overlays (`deployment/kubernetes/`).
- Comprehensive Pytest test suite (`tests/`).
- Complete enterprise documentation suite (`docs/`).
