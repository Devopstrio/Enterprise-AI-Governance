<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# Enterprise-AI-Governance

### Production Blueprint for LLM Guardrails, Hallucination Evaluation, & EU AI Act Compliance

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg?style=flat-square)](https://python.org)
[![EU AI Act Compliant](https://img.shields.io/badge/EU_AI_Act-Compliant_Auditor-8B5CF6?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Overview

The **Enterprise AI Governance** accelerator provides a production-grade Python SDK and platform infrastructure for LLM safety guardrails, prompt injection defense, real-time hallucination evaluation, and automated EU AI Act / NIST AI RMF compliance auditing.

## Executive Summary

As enterprise organizations deploy Large Language Models (LLMs) and generative AI applications into production, mitigating risks such as PII data leaks, prompt injection jailbreaks, model hallucination, and regulatory compliance violations becomes critical.

This repository delivers an end-to-end Python 3.9+ SDK (`src/ai_governance`), OpenTofu IaC modules (`terraform/`), and Kubernetes deployment overlays (`deployment/kubernetes/`) engineered to enterprise standards comparable to reference architectures maintained by Microsoft Azure, AWS Samples, and HashiCorp.

## Architecture

![Architecture Diagram](images/architecture.png)

### High-Level Execution Sequence

```mermaid
graph TD
    UserPrompt["User Prompt / LLM Request"] --> Guardrail["Prompt Sanitizer Guardrail"]
    Guardrail --> LLM["Enterprise LLM Service"]
    LLM --> Evaluator["Hallucination & Faithfulness Evaluator"]
    Evaluator --> Auditor["EU AI Act Compliance Auditor"]
    Auditor --> GovernanceDashboard["AI Governance & Safety Dashboard"]
```

## Core Capabilities

- **Prompt Safety Guardrails**: Intercepts input prompts (`src/ai_governance/guardrails`), automatically redacting PII (Emails, SSNs) and blocking prompt injection jailbreak attacks.
- **Hallucination Evaluator**: Measures model output faithfulness (`src/ai_governance/evaluators`) against ground truth RAG knowledge contexts, outputting 0.0-1.0 hallucination risk probabilities.
- **EU AI Act Auditor**: Classifies AI deployments (`src/ai_governance/compliance`) into regulatory risk categories (Unacceptable, High-Risk, Limited-Risk) and mandates compliance mitigations.
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for VPC, IAM, ECS, and CloudWatch hallucination rate alarms.
- **Kubernetes Production Overlays**: Kustomize environment overlays (`dev`, `test`, `prod`) for declarative GitOps deployment.

## Repository Structure

```
Enterprise-AI-Governance/
├── .github/              # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/         # Mermaid sequence flow diagrams
├── deployment/           # Kubernetes manifests & Kustomize environment overlays
├── docs/                 # Enterprise architectural, deployment, & operational guides
├── examples/             # Real-world request/response JSON payloads
├── images/               # High-resolution architecture & workflow diagrams
├── src/ai_governance/    # Python SDK (guardrails, evaluators, compliance)
├── terraform/            # Multi-cloud OpenTofu / Terraform IaC modules
├── tests/                # Unit, integration, and API test suites
├── Dockerfile            # Container build specification
├── docker-compose.yml    # Multi-container local orchestration
├── pyproject.toml        # PEP 621 package configuration
└── README.md             # Accelerator documentation manual
```

## Technology Stack

- **Core SDK**: Python 3.9+, Pydantic v2, FastAPI
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Container Orchestration**: Docker, Docker Compose, Kubernetes 1.28+
- **Testing & Quality**: Pytest, GitHub Actions CI

## Quick Start

```bash
# Clone repository
git clone https://github.com/Devopstrio/Enterprise-AI-Governance.git
cd Enterprise-AI-Governance

# Install package locally
pip install -e .[dev]

# Run automated test suite
pytest -v tests/
```

## Docker

```bash
# Build and run AI governance container
docker build -t devopstrio/enterprise-ai-governance:latest .
docker-compose up --build -d
```

## Terraform

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

## Kubernetes

```bash
# Apply production overlay via Kustomize
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## Documentation

- [`docs/Architecture.md`](docs/Architecture.md) &mdash; Detailed architectural design specifications
- [`docs/GettingStarted.md`](docs/GettingStarted.md) &mdash; Local setup and installation manual
- [`docs/ImplementationGuide.md`](docs/ImplementationGuide.md) &mdash; Custom Python AI governance integration guide
- [`docs/DeploymentGuide.md`](docs/DeploymentGuide.md) &mdash; Multi-cloud Kubernetes & Terraform deployment
- [`docs/RepositoryGuide.md`](docs/RepositoryGuide.md) &mdash; Repository layout and module guide
- [`docs/Roadmap.md`](docs/Roadmap.md) &mdash; Future feature roadmap
- [`docs/FAQ.md`](docs/FAQ.md) &mdash; Frequently asked questions

## Examples

- [`examples/prompt-injection-guard/`](examples/prompt-injection-guard/) &mdash; Prompt injection & PII redaction payload
- [`examples/hallucination-detection/`](examples/hallucination-detection/) &mdash; LLM response hallucination evaluation payload
- [`examples/eu-ai-act-audit/`](examples/eu-ai-act-audit/) &mdash; EU AI Act risk tier compliance audit payload

## Testing

```bash
# Execute unit, integration, and API test suites
pytest -v tests/
```

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities and vulnerability handling protocols.

## Observability

The platform exports structured CloudWatch log groups (`/aws/ai-governance/enterprise-ai-governance`) and metric alarms for real-time hallucination probability monitoring.

## Multi-Cloud Strategy

Infrastructure blueprints support AWS ECS/VPC deployment with modular extensions for Azure OpenAI Service and Google Vertex AI environments.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including reverse proxy AI safety gateways and toxicity filter integrations.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for contribution guidelines and community standards.

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
