resource "aws_cloudwatch_log_group" "ai_log_group" {
  name              = "/aws/ai-governance/enterprise-ai-governance"
  retention_in_days = 30
}
