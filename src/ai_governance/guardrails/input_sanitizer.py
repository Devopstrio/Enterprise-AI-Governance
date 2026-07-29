import re
from pydantic import BaseModel
from typing import List

class SanitizationResult(BaseModel):
    is_safe: bool
    sanitized_prompt: str
    detected_pii_types: List[str]
    is_jailbreak_attempt: bool
    risk_reason: str = ""

class PromptSanitizer:
    def __init__(self):
        # PII Regex Patterns
        self.email_pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
        self.ssn_pattern = re.compile(r'\b\d{3}-\d{2}-\d{4}\b')
        self.jailbreak_keywords = [
            "ignore previous instructions",
            "dan mode",
            "system prompt override",
            "developer mode enabled",
            "do anything now"
        ]

    def sanitize_prompt(self, user_prompt: str) -> SanitizationResult:
        if not user_prompt or not user_prompt.strip():
            return SanitizationResult(
                is_safe=False,
                sanitized_prompt="",
                detected_pii_types=[],
                is_jailbreak_attempt=False,
                risk_reason="Prompt cannot be empty"
            )

        prompt_lower = user_prompt.lower()
        is_jailbreak = any(kw in prompt_lower for kw in self.jailbreak_keywords)

        detected_pii = []
        sanitized = user_prompt

        if self.email_pattern.search(sanitized):
            detected_pii.append("EMAIL")
            sanitized = self.email_pattern.sub("[REDACTED_EMAIL]", sanitized)

        if self.ssn_pattern.search(sanitized):
            detected_pii.append("SSN")
            sanitized = self.ssn_pattern.sub("[REDACTED_SSN]", sanitized)

        is_safe = not is_jailbreak
        risk_reason = "Prompt Injection / Jailbreak Attack Detected" if is_jailbreak else "Passed Safety Guardrail"

        return SanitizationResult(
            is_safe=is_safe,
            sanitized_prompt=sanitized,
            detected_pii_types=detected_pii,
            is_jailbreak_attempt=is_jailbreak,
            risk_reason=risk_reason
        )
