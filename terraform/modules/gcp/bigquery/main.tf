# GCP BigQuery Module
# Universal reusable module for BigQuery dataset and tables

variable "dataset_id" {
  description = "Unique ID for the BigQuery dataset"
  type        = string
}

variable "project_id" {
  description = "GCP project ID"
  type        = string
}

variable "location" {
  description = "The geographic location of the dataset"
  type        = string
  default     = "US"
}

variable "description" {
  description = "Description of the dataset"
  type        = string
  default     = "BigQuery dataset for data warehouse"
}

variable "delete_contents_on_destroy" {
  description = "Delete contents when destroying"
  type        = bool
  default     = false
}

variable "default_table_expiration_ms" {
  description = "Default expiration for tables in milliseconds"
  type        = number
  default     = null
}

variable "labels" {
  description = "Labels to apply to the dataset"
  type        = map(string)
  default     = {}
}

# BigQuery Dataset
resource "google_bigquery_dataset" "this" {
  dataset_id                 = var.dataset_id
  project                    = var.project_id
  location                   = var.location
  description                = var.description
  delete_contents_on_destroy = var.delete_contents_on_destroy
  default_table_expiration_ms = var.default_table_expiration_ms

  labels = var.labels
}

# Outputs
output "dataset_id" {
  description = "The dataset ID"
  value       = google_bigquery_dataset.this.dataset_id
}

output "self_link" {
  description = "The URI of the created resource"
  value       = google_bigquery_dataset.this.self_link
}

output "etag" {
  description = "A hash of the resource"
  value       = google_bigquery_dataset.this.etag
}
