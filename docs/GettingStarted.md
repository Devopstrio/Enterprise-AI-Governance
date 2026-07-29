# Getting Started Guide: Enterprise AI Governance

Welcome to **Enterprise AI Governance**. This guide provides step-by-step instructions for installation, Python setup, and running test suites.

## Prerequisites

- Python `>= 3.9.0`
- OpenTofu `>= 1.6.0` or Terraform `>= 1.6.0`
- Kubernetes `kubectl` CLI

## Local Installation

```bash
# Clone the repository
git clone https://github.com/Devopstrio/Enterprise-AI-Governance.git
cd Enterprise-AI-Governance

# Install package locally
pip install -e .[dev]

# Run automated test suite
pytest -v tests/
```
