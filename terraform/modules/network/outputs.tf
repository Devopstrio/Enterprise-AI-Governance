output "vpc_id" {
  value       = aws_vpc.ai_governance_vpc.id
  description = "Provisioned VPC ID"
}
