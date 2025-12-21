# AWS Glue Module
# Universal reusable module for AWS Glue resources

variable "database_name" {
  description = "Name of the Glue database"
  type        = string
}

variable "database_description" {
  description = "Description of the Glue database"
  type        = string
  default     = "Glue database for data catalog"
}

variable "create_crawler" {
  description = "Whether to create a crawler"
  type        = bool
  default     = false
}

variable "crawler_name" {
  description = "Name of the Glue crawler"
  type        = string
  default     = null
}

variable "crawler_role_arn" {
  description = "IAM role ARN for the crawler"
  type        = string
  default     = null
}

variable "s3_targets" {
  description = "S3 targets for the crawler"
  type = list(object({
    path = string
  }))
  default = []
}

variable "tags" {
  description = "Tags to apply to resources"
  type        = map(string)
  default     = {}
}

# Glue Database
resource "aws_glue_catalog_database" "this" {
  name        = var.database_name
  description = var.database_description

  tags = var.tags
}

# Glue Crawler (optional)
resource "aws_glue_crawler" "this" {
  count = var.create_crawler ? 1 : 0

  database_name = aws_glue_catalog_database.this.name
  name          = var.crawler_name
  role          = var.crawler_role_arn

  dynamic "s3_target" {
    for_each = var.s3_targets
    content {
      path = s3_target.value.path
    }
  }

  tags = var.tags
}

# Outputs
output "database_name" {
  description = "Name of the Glue database"
  value       = aws_glue_catalog_database.this.name
}

output "database_arn" {
  description = "ARN of the Glue database"
  value       = aws_glue_catalog_database.this.arn
}

output "crawler_name" {
  description = "Name of the Glue crawler"
  value       = var.create_crawler ? aws_glue_crawler.this[0].name : null
}
