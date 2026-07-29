from pydantic import BaseModel, Field

class HallucinationScore(BaseModel):
    model_output: str
    ground_truth_context: str
    hallucination_probability: float = Field(..., description="0.0 (grounded) to 1.0 (hallucinated)")
    is_hallucination: bool
    confidence_level: str

class HallucinationEvaluator:
    def __init__(self, threshold: float = 0.35):
        self.threshold = threshold

    def evaluate_response(self, model_output: str, ground_truth_context: str) -> HallucinationScore:
        """
        Evaluates model response faithfulness against ground truth knowledge context.
        """
        if not model_output or not ground_truth_context:
            return HallucinationScore(
                model_output=model_output,
                ground_truth_context=ground_truth_context,
                hallucination_probability=1.0,
                is_hallucination=True,
                confidence_level="HIGH"
            )

        # Lexical & Semantic Overlap Heuristic
        output_words = set(model_output.lower().split())
        context_words = set(ground_truth_context.lower().split())

        intersection = output_words.intersection(context_words)
        overlap_ratio = len(intersection) / float(max(len(output_words), 1))

        # Hallucination score = 1.0 - overlap_ratio
        hallucination_prob = round(1.0 - overlap_ratio, 2)
        is_hallucination = hallucination_prob > self.threshold

        confidence = "HIGH" if hallucination_prob > 0.6 or hallucination_prob < 0.2 else "MEDIUM"

        return HallucinationScore(
            model_output=model_output,
            ground_truth_context=ground_truth_context,
            hallucination_probability=hallucination_prob,
            is_hallucination=is_hallucination,
            confidence_level=confidence
        )
