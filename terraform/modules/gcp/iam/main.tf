# GCP IAM Module
# Universal reusable module for GCP service accounts and IAM

variable "service_account_id" {
  description = "The account id that is used to generate the service account email address"
  type        = string
}

variable "project_id" {
  description = "GCP project ID"
  type        = string
}

variable "display_name" {
  description = "Display name for the service account"
  type        = string
  default     = null
}

variable "description" {
  description = "Description of the service account"
  type        = string
  default     = "Service account for data pipeline"
}

variable "project_roles" {
  description = "List of roles to grant at the project level"
  type        = list(string)
  default     = []
}

# Service Account
resource "google_service_account" "this" {
  account_id   = var.service_account_id
  project      = var.project_id
  display_name = var.display_name
  description  = var.description
}

# Project IAM Bindings
resource "google_project_iam_member" "this" {
  for_each = toset(var.project_roles)

  project = var.project_id
  role    = each.value
  member  = "serviceAccount:${google_service_account.this.email}"
}

# Outputs
output "email" {
  description = "The email address of the service account"
  value       = google_service_account.this.email
}

output "name" {
  description = "The fully-qualified name of the service account"
  value       = google_service_account.this.name
}

output "unique_id" {
  description = "The unique id of the service account"
  value       = google_service_account.this.unique_id
}
