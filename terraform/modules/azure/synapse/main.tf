# Azure Synapse Module
# Universal reusable module for Azure Synapse Analytics

variable "workspace_name" {
  description = "Name of the Synapse workspace"
  type        = string
}

variable "resource_group_name" {
  description = "Name of the resource group"
  type        = string
}

variable "location" {
  description = "Azure location"
  type        = string
}

variable "storage_account_name" {
  description = "Name of the associated storage account"
  type        = string
}

variable "filesystem_name" {
  description = "Name of the data lake filesystem"
  type        = string
}

variable "sql_administrator_login" {
  description = "SQL administrator login"
  type        = string
  default     = "sqladmin"
}

variable "sql_administrator_password" {
  description = "SQL administrator password"
  type        = string
  sensitive   = true
}

variable "managed_resource_group_name" {
  description = "Name of the managed resource group"
  type        = string
  default     = null
}

variable "tags" {
  description = "Tags to apply to resources"
  type        = map(string)
  default     = {}
}

# Synapse Workspace
resource "azurerm_synapse_workspace" "this" {
  name                                 = var.workspace_name
  resource_group_name                  = var.resource_group_name
  location                            = var.location
  storage_data_lake_gen2_filesystem_id = azurerm_storage_data_lake_gen2_filesystem.this.id
  sql_administrator_login             = var.sql_administrator_login
  sql_administrator_login_password    = var.sql_administrator_password
  managed_resource_group_name         = var.managed_resource_group_name

  identity {
    type = "SystemAssigned"
  }

  tags = var.tags
}

# Storage Account
resource "azurerm_storage_account" "this" {
  name                     = var.storage_account_name
  resource_group_name      = var.resource_group_name
  location                 = var.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
  account_kind             = "StorageV2"
  is_hns_enabled          = true

  tags = var.tags
}

# Data Lake Gen2 Filesystem
resource "azurerm_storage_data_lake_gen2_filesystem" "this" {
  name               = var.filesystem_name
  storage_account_id = azurerm_storage_account.this.id
}

# Outputs
output "workspace_id" {
  description = "The ID of the Synapse workspace"
  value       = azurerm_synapse_workspace.this.id
}

output "workspace_endpoint" {
  description = "The connectivity endpoints for the Synapse workspace"
  value       = azurerm_synapse_workspace.this.connectivity_endpoints
}

output "storage_account_id" {
  description = "The ID of the storage account"
  value       = azurerm_storage_account.this.id
}
