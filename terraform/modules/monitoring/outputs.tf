output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.hallucination_spike_alarm.arn
  description = "CloudWatch Alarm ARN"
}
