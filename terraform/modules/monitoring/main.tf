resource "aws_cloudwatch_metric_alarm" "hallucination_spike_alarm" {
  alarm_name          = "ai-hallucination-rate-high"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "HallucinationProbability"
  namespace           = "Devopstrio/AIGovernance"
  period              = 300
  statistic           = "Average"
  threshold           = 0.35
  alarm_description   = "Alarm when average LLM hallucination probability exceeds 0.35 threshold"
}
