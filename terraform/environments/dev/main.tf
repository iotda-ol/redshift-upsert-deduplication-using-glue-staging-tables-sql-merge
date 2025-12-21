# AWS Development Environment Configuration
# Orchestrates all AWS modules for development environment

terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Environment = "dev"
      Project     = "redshift-upsert-deduplication"
      ManagedBy   = "Terraform"
    }
  }
}

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "redshift-dedup"
}

# VPC Module
module "vpc" {
  source = "../../modules/aws/vpc"

  vpc_name           = "${var.project_name}-dev-vpc"
  vpc_cidr           = "10.0.0.0/16"
  availability_zones = ["${var.aws_region}a", "${var.aws_region}b"]
  
  public_subnet_cidrs  = ["10.0.1.0/24", "10.0.2.0/24"]
  private_subnet_cidrs = ["10.0.10.0/24", "10.0.20.0/24"]
  
  enable_nat_gateway = true

  tags = {
    Environment = "dev"
  }
}

# S3 Module
module "s3_data" {
  source = "../../modules/aws/s3"

  bucket_name         = "${var.project_name}-dev-data-${data.aws_caller_identity.current.account_id}"
  enable_versioning   = true
  enable_encryption   = true
  block_public_access = true

  lifecycle_rules = [
    {
      id                        = "archive-old-data"
      enabled                   = true
      expiration_days          = 90
      transition_days          = 30
      transition_storage_class = "GLACIER"
    }
  ]

  tags = {
    Environment = "dev"
    Purpose     = "data-storage"
  }
}

module "s3_staging" {
  source = "../../modules/aws/s3"

  bucket_name         = "${var.project_name}-dev-staging-${data.aws_caller_identity.current.account_id}"
  enable_versioning   = true
  enable_encryption   = true
  block_public_access = true

  tags = {
    Environment = "dev"
    Purpose     = "staging"
  }
}

# IAM Role for Glue
module "glue_role" {
  source = "../../modules/aws/iam"

  role_name        = "${var.project_name}-dev-glue-role"
  role_description = "IAM role for Glue ETL jobs"
  
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "glue.amazonaws.com"
        }
      }
    ]
  })

  managed_policy_arns = [
    "arn:aws:iam::aws:policy/service-role/AWSGlueServiceRole"
  ]

  inline_policies = {
    s3_access = jsonencode({
      Version = "2012-10-17"
      Statement = [
        {
          Effect = "Allow"
          Action = [
            "s3:GetObject",
            "s3:PutObject",
            "s3:DeleteObject",
            "s3:ListBucket"
          ]
          Resource = [
            module.s3_data.bucket_arn,
            "${module.s3_data.bucket_arn}/*",
            module.s3_staging.bucket_arn,
            "${module.s3_staging.bucket_arn}/*"
          ]
        }
      ]
    })
  }

  tags = {
    Environment = "dev"
  }
}

# Glue Module
module "glue" {
  source = "../../modules/aws/glue"

  database_name        = "${var.project_name}_dev_catalog"
  database_description = "Glue catalog for development environment"
  
  create_crawler     = true
  crawler_name       = "${var.project_name}-dev-crawler"
  crawler_role_arn   = module.glue_role.role_arn
  
  s3_targets = [
    {
      path = "s3://${module.s3_data.bucket_id}/raw/"
    }
  ]

  tags = {
    Environment = "dev"
  }
}

# Security Group for Redshift
resource "aws_security_group" "redshift" {
  name        = "${var.project_name}-dev-redshift-sg"
  description = "Security group for Redshift cluster"
  vpc_id      = module.vpc.vpc_id

  ingress {
    from_port   = 5439
    to_port     = 5439
    protocol    = "tcp"
    cidr_blocks = [module.vpc.vpc_cidr]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "${var.project_name}-dev-redshift-sg"
    Environment = "dev"
  }
}

# Redshift Module
module "redshift" {
  source = "../../modules/aws/redshift"

  cluster_identifier     = "${var.project_name}-dev-cluster"
  database_name          = "devdb"
  master_username        = "admin"
  master_password        = var.redshift_master_password
  node_type              = "dc2.large"
  number_of_nodes        = 1
  subnet_ids             = module.vpc.private_subnet_ids
  vpc_security_group_ids = [aws_security_group.redshift.id]
  publicly_accessible    = false
  encrypted              = true
  skip_final_snapshot    = true

  tags = {
    Environment = "dev"
  }
}

# Shared Monitoring Module
module "monitoring" {
  source = "../../modules/shared/monitoring"

  environment    = "dev"
  project_name   = var.project_name
  cloud_provider = "aws"
  enable_alerts  = true

  tags = {
    Environment = "dev"
  }
}

# Shared Security Module
module "security" {
  source = "../../modules/shared/security"

  environment      = "dev"
  cloud_provider   = "aws"
  enable_encryption = true
  enable_logging    = true

  tags = {
    Environment = "dev"
  }
}

# Data Sources
data "aws_caller_identity" "current" {}

# Variables
variable "redshift_master_password" {
  description = "Master password for Redshift cluster"
  type        = string
  sensitive   = true
}

# Outputs
output "vpc_id" {
  description = "VPC ID"
  value       = module.vpc.vpc_id
}

output "redshift_endpoint" {
  description = "Redshift cluster endpoint"
  value       = module.redshift.cluster_endpoint
}

output "s3_data_bucket" {
  description = "S3 data bucket name"
  value       = module.s3_data.bucket_id
}

output "s3_staging_bucket" {
  description = "S3 staging bucket name"
  value       = module.s3_staging.bucket_id
}

output "glue_database" {
  description = "Glue database name"
  value       = module.glue.database_name
}
