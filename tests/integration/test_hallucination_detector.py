from src.ai_governance.evaluators.hallucination_detector import HallucinationEvaluator

def test_hallucination_evaluation_grounded():
    evaluator = HallucinationEvaluator(threshold=0.35)
    context = "Devopstrio offers autonomous agent engineering and cloud governance accelerators."
    output = "Devopstrio provides cloud governance accelerators."

    score = evaluator.evaluate_response(output, context)
    assert score.is_hallucination is False
    assert score.hallucination_probability < 0.35

def test_hallucination_evaluation_hallucinated():
    evaluator = HallucinationEvaluator(threshold=0.35)
    context = "The product is a cloud cost governance module written in Go."
    output = "The product is a quantum computing framework built with Rust."

    score = evaluator.evaluate_response(output, context)
    assert score.is_hallucination is True
    assert score.hallucination_probability > 0.35
