# AWS Redshift Module
# Universal reusable module for Redshift cluster provisioning

variable "cluster_identifier" {
  description = "Unique identifier for the Redshift cluster"
  type        = string
}

variable "database_name" {
  description = "Name of the database to create"
  type        = string
}

variable "master_username" {
  description = "Master username for the cluster"
  type        = string
  default     = "admin"
}

variable "master_password" {
  description = "Master password for the cluster"
  type        = string
  sensitive   = true
}

variable "node_type" {
  description = "Node type for the cluster"
  type        = string
  default     = "dc2.large"
}

variable "number_of_nodes" {
  description = "Number of nodes in the cluster"
  type        = number
  default     = 2
}

variable "subnet_ids" {
  description = "List of subnet IDs for the cluster"
  type        = list(string)
}

variable "vpc_security_group_ids" {
  description = "List of VPC security group IDs"
  type        = list(string)
}

variable "publicly_accessible" {
  description = "Whether the cluster is publicly accessible"
  type        = bool
  default     = false
}

variable "encrypted" {
  description = "Whether the cluster is encrypted"
  type        = bool
  default     = true
}

variable "kms_key_id" {
  description = "KMS key ID for encryption"
  type        = string
  default     = null
}

variable "skip_final_snapshot" {
  description = "Whether to skip final snapshot"
  type        = bool
  default     = false
}

variable "tags" {
  description = "Tags to apply to resources"
  type        = map(string)
  default     = {}
}

# Subnet Group
resource "aws_redshift_subnet_group" "this" {
  name       = "${var.cluster_identifier}-subnet-group"
  subnet_ids = var.subnet_ids

  tags = merge(
    var.tags,
    {
      Name = "${var.cluster_identifier}-subnet-group"
    }
  )
}

# Redshift Cluster
resource "aws_redshift_cluster" "this" {
  cluster_identifier        = var.cluster_identifier
  database_name            = var.database_name
  master_username          = var.master_username
  master_password          = var.master_password
  node_type                = var.node_type
  number_of_nodes          = var.number_of_nodes
  cluster_subnet_group_name = aws_redshift_subnet_group.this.name
  vpc_security_group_ids   = var.vpc_security_group_ids
  publicly_accessible      = var.publicly_accessible
  encrypted                = var.encrypted
  kms_key_id              = var.kms_key_id
  skip_final_snapshot     = var.skip_final_snapshot

  tags = merge(
    var.tags,
    {
      Name = var.cluster_identifier
    }
  )
}

# Outputs
output "cluster_id" {
  description = "The Redshift cluster ID"
  value       = aws_redshift_cluster.this.id
}

output "cluster_endpoint" {
  description = "The connection endpoint"
  value       = aws_redshift_cluster.this.endpoint
}

output "cluster_arn" {
  description = "The ARN of the Redshift cluster"
  value       = aws_redshift_cluster.this.arn
}

output "cluster_database_name" {
  description = "The name of the default database"
  value       = aws_redshift_cluster.this.database_name
}
