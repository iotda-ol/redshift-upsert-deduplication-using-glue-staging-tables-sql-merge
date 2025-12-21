#!/bin/bash
# Deployment script for AWS infrastructure

set -e

ENVIRONMENT=${1:-dev}
REGION=${2:-us-east-1}

echo "Deploying to environment: $ENVIRONMENT in region: $REGION"

# Navigate to environment directory
cd "$(dirname "$0")/../../terraform/environments/$ENVIRONMENT"

# Initialize Terraform
echo "Initializing Terraform..."
terraform init

# Validate configuration
echo "Validating Terraform configuration..."
terraform validate

# Plan deployment
echo "Planning deployment..."
terraform plan -out=tfplan

# Confirm deployment
read -p "Do you want to apply this plan? (yes/no): " CONFIRM

if [ "$CONFIRM" = "yes" ]; then
    echo "Applying Terraform plan..."
    terraform apply tfplan
    
    echo "Deployment completed successfully!"
    
    # Output important values
    echo ""
    echo "=== Deployment Outputs ==="
    terraform output
else
    echo "Deployment cancelled."
    rm -f tfplan
fi
