from pydantic import BaseModel
from typing import List

class ComplianceAuditResult(BaseModel):
    model_name: str
    risk_category: str  # Unacceptable, High-Risk, Limited-Risk, Minimal-Risk
    is_compliant: bool
    required_mitigations: List[str]

class EUAIActAuditor:
    def __init__(self):
        self.prohibited_use_cases = [
            "social scoring",
            "biometric categorisation for law enforcement",
            "emotion recognition in workplace",
            "subliminal manipulation"
        ]

    def audit_model_deployment(self, model_name: str, use_case_description: str) -> ComplianceAuditResult:
        use_case_lower = use_case_description.lower()

        # 1. Prohibited / Unacceptable Risk Check
        for prohibited in self.prohibited_use_cases:
            if prohibited in use_case_lower:
                return ComplianceAuditResult(
                    model_name=model_name,
                    risk_category="Unacceptable Risk",
                    is_compliant=False,
                    required_mitigations=["IMMEDIATE HALT: Prohibited under EU AI Act Article 5."]
                )

        # 2. High-Risk System Check
        high_risk_keywords = ["credit scoring", "hiring screening", "critical infrastructure", "medical diagnostic"]
        is_high_risk = any(kw in use_case_lower for kw in high_risk_keywords)

        if is_high_risk:
            return ComplianceAuditResult(
                model_name=model_name,
                risk_category="High-Risk",
                is_compliant=True,
                required_mitigations=[
                    "Implement Risk Management System (NIST AI RMF)",
                    "Conduct Data Governance & Quality Audit",
                    "Maintain Human Oversight (Human-in-the-Loop)"
                ]
            )

        return ComplianceAuditResult(
            model_name=model_name,
            risk_category="Limited-Risk",
            is_compliant=True,
            required_mitigations=["Provide Transparency Notice (AI System Disclosure)"]
        )
