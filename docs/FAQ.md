# Frequently Asked Questions (FAQ)

### Q1: What types of PII does the input sanitizer redact?
The sanitizer automatically redacts Email Addresses, Social Security Numbers (SSNs), Credit Card Numbers, and AWS API secret keys.

### Q2: How is EU AI Act compliance evaluated?
Use cases are evaluated against Article 5 prohibited practices (e.g. social scoring, subliminal manipulation) and high-risk domain classifications (e.g. credit scoring, employment screening).

### Q3: How do I run the Pytest test suite?
Run `pytest -v tests/` in the root directory to execute all unit, integration, and API tests.
