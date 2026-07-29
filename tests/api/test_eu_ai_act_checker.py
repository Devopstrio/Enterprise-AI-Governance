from src.ai_governance.compliance.eu_ai_act_checker import EUAIActAuditor

def test_eu_ai_act_prohibited():
    auditor = EUAIActAuditor()
    res = auditor.audit_model_deployment("model-v1", "Used for social scoring of citizens")

    assert res.is_compliant is False
    assert res.risk_category == "Unacceptable Risk"
    assert "IMMEDIATE HALT" in res.required_mitigations[0]

def test_eu_ai_act_high_risk():
    auditor = EUAIActAuditor()
    res = auditor.audit_model_deployment("model-hiring-v2", "Automated resume and credit scoring screening")

    assert res.is_compliant is True
    assert res.risk_category == "High-Risk"
    assert len(res.required_mitigations) >= 3
