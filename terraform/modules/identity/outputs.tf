output "role_arn" {
  value       = aws_iam_role.ai_governance_role.arn
  description = "IAM Role ARN"
}
