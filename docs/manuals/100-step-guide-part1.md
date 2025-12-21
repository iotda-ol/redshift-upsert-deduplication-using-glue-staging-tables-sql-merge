# Complete Guide: Multi-Cloud Data Pipeline - Novice to Expert (100 Steps)

## Table of Contents
- [Beginner Level (Steps 1-25)](#beginner-level-steps-1-25)
- [Intermediate Level (Steps 26-50)](#intermediate-level-steps-26-50)
- [Advanced Level (Steps 51-75)](#advanced-level-steps-51-75)
- [Expert Level (Steps 76-100)](#expert-level-steps-76-100)

---

## Beginner Level (Steps 1-25)

### Understanding the Basics

#### Step 1: Understanding Cloud Computing
**Objective**: Learn what cloud computing is and why it matters
- Read about cloud computing fundamentals
- Understand the difference between IaaS, PaaS, and SaaS
- Learn about the three major cloud providers: AWS, GCP, and Azure
- **Resources**: AWS Cloud Practitioner documentation, GCP Basics, Azure Fundamentals

#### Step 2: Setting Up Your Development Environment
**Objective**: Prepare your local machine for development
```bash
# Install essential tools
# Python 3.8+
python --version

# Git
git --version

# Code editor (VS Code, PyCharm, etc.)
code --version
```

#### Step 3: Understanding Version Control with Git
**Objective**: Master basic Git operations
```bash
# Clone this repository
git clone https://github.com/iotda-ol/redshift-upsert-deduplication-using-glue-staging-tables-sql-merge.git
cd redshift-upsert-deduplication-using-glue-staging-tables-sql-merge

# Basic Git commands
git status
git add .
git commit -m "My first commit"
git push origin main
```

#### Step 4: Understanding the Project Structure
**Objective**: Familiarize yourself with the repository organization
- Explore the folder structure
- Read the README.md file
- Understand where different components are located:
  - `/terraform` - Infrastructure as Code
  - `/src/python` - Application code
  - `/docs` - Documentation
  - `/config` - Configuration files

#### Step 5: Introduction to Python
**Objective**: Learn Python basics if you're new to programming
- Variables and data types
- Functions and classes
- Modules and packages
- Error handling with try/except

#### Step 6: Setting Up Python Virtual Environment
**Objective**: Create isolated Python environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install boto3 psycopg2-binary google-cloud-storage google-cloud-bigquery
```

#### Step 7: Understanding Data Warehousing Concepts
**Objective**: Learn what data warehouses are
- **Data Warehouse**: Centralized repository for structured data
- **ETL**: Extract, Transform, Load - process of moving data
- **OLTP vs OLAP**: Transaction processing vs analytical processing
- **Star Schema**: Common data warehouse design pattern

#### Step 8: Introduction to SQL
**Objective**: Learn basic SQL queries
```sql
-- Basic SELECT
SELECT * FROM users;

-- Filtering
SELECT name, email FROM users WHERE active = true;

-- Joins
SELECT u.name, o.order_date
FROM users u
JOIN orders o ON u.id = o.user_id;

-- Aggregations
SELECT COUNT(*), AVG(amount) FROM orders;
```

#### Step 9: Understanding Amazon Redshift
**Objective**: Learn about Redshift architecture
- Columnar storage engine
- Cluster and node architecture
- Distribution styles (KEY, ALL, EVEN)
- Sort keys for query optimization
- **Read**: AWS Redshift documentation

#### Step 10: Understanding AWS S3
**Objective**: Learn about object storage
- Buckets and objects
- Storage classes (Standard, IA, Glacier)
- Bucket policies and IAM
- Versioning and lifecycle policies

#### Step 11: Introduction to Infrastructure as Code (IaC)
**Objective**: Understand IaC principles
- Benefits of IaC: repeatability, version control, documentation
- Declarative vs imperative approaches
- Popular IaC tools: Terraform, CloudFormation, ARM templates

#### Step 12: Terraform Basics
**Objective**: Learn Terraform fundamentals
```hcl
# Basic Terraform syntax
terraform {
  required_version = ">= 1.0"
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "example" {
  bucket = "my-bucket"
}
```

#### Step 13: Understanding Cloud IAM
**Objective**: Learn identity and access management
- Users, groups, and roles
- Policies and permissions
- Principle of least privilege
- Service accounts and keys

#### Step 14: AWS CLI Setup
**Objective**: Install and configure AWS CLI
```bash
# Install AWS CLI
pip install awscli

# Configure credentials
aws configure
# Enter: Access Key ID, Secret Access Key, Region, Output format

# Test configuration
aws s3 ls
```

#### Step 15: Understanding Data Deduplication
**Objective**: Learn why and how to deduplicate data
- **Problem**: Duplicate records cause incorrect analytics
- **Solution**: Use primary keys to identify duplicates
- **Methods**: 
  - Window functions (ROW_NUMBER)
  - DISTINCT queries
  - Staging table approach

#### Step 16: Introduction to AWS Glue
**Objective**: Understand Glue ETL service
- Serverless ETL service
- Glue Data Catalog
- Glue Crawlers for schema discovery
- Glue Jobs for data transformation

#### Step 17: Understanding the Upsert Pattern
**Objective**: Learn the merge/upsert operation
```sql
-- Redshift upsert pattern
BEGIN TRANSACTION;
DELETE FROM target_table
USING staging_table
WHERE target_table.id = staging_table.id;

INSERT INTO target_table
SELECT * FROM staging_table;
END TRANSACTION;
```

#### Step 18: Reading Configuration Files
**Objective**: Understand JSON configuration
```python
import json

# Load configuration
with open('config/dev.json', 'r') as f:
    config = json.load(f)

# Access nested values
aws_region = config['aws']['region']
```

#### Step 19: Understanding Logging
**Objective**: Learn proper logging practices
```python
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Log messages
logger.info("Process started")
logger.warning("Low disk space")
logger.error("Connection failed")
```

#### Step 20: Working with Environment Variables
**Objective**: Secure configuration management
```bash
# Set environment variables (Linux/Mac)
export AWS_REGION=us-east-1
export REDSHIFT_HOST=my-cluster.redshift.amazonaws.com

# Set environment variables (Windows)
set AWS_REGION=us-east-1

# Access in Python
import os
aws_region = os.getenv('AWS_REGION')
```

#### Step 21: Understanding Database Connections
**Objective**: Connect to databases in Python
```python
import psycopg2

# Connect to Redshift
conn = psycopg2.connect(
    host='redshift-cluster.region.redshift.amazonaws.com',
    port=5439,
    database='mydb',
    user='admin',
    password='password'
)

# Execute query
cursor = conn.cursor()
cursor.execute("SELECT * FROM users LIMIT 10")
results = cursor.fetchall()
```

#### Step 22: Basic Error Handling
**Objective**: Handle errors gracefully
```python
try:
    # Risky operation
    result = divide(10, 0)
except ZeroDivisionError as e:
    logger.error(f"Division error: {e}")
except Exception as e:
    logger.error(f"Unexpected error: {e}")
finally:
    # Cleanup
    conn.close()
```

#### Step 23: Understanding File Formats
**Objective**: Learn common data formats
- **CSV**: Comma-separated values, simple but limited
- **JSON**: JavaScript Object Notation, flexible structure
- **Parquet**: Columnar format, optimized for analytics
- **Avro**: Row-based format with schema evolution

#### Step 24: Reading and Writing Files in Python
**Objective**: File I/O operations
```python
# Read CSV
import csv
with open('data.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)

# Write JSON
import json
data = {'name': 'John', 'age': 30}
with open('output.json', 'w') as f:
    json.dump(data, f, indent=2)
```

#### Step 25: Basic Testing
**Objective**: Write simple tests
```python
import unittest

class TestDataProcessor(unittest.TestCase):
    def test_deduplication(self):
        input_data = [1, 2, 2, 3]
        result = deduplicate(input_data)
        self.assertEqual(result, [1, 2, 3])

if __name__ == '__main__':
    unittest.main()
```

---

## Intermediate Level (Steps 26-50)

### Building and Deploying Infrastructure

#### Step 26: AWS Account Setup
**Objective**: Create and configure AWS account
- Sign up for AWS account
- Enable MFA for root user
- Create IAM admin user
- Set up billing alerts
- Review AWS Free Tier limits

#### Step 27: Understanding VPC and Networking
**Objective**: Learn AWS networking basics
- VPC (Virtual Private Cloud)
- Subnets (public and private)
- Internet Gateway and NAT Gateway
- Route tables
- Security groups

#### Step 28: Creating VPC with Terraform
**Objective**: Deploy network infrastructure
```bash
cd terraform/modules/aws/vpc

# Review the module
cat main.tf

# Use the module in your environment
cd ../../environments/dev

# Initialize Terraform
terraform init

# Plan changes
terraform plan

# Apply (deploy)
terraform apply
```

#### Step 29: S3 Bucket Creation and Configuration
**Objective**: Create S3 buckets for data storage
```bash
# Navigate to S3 module
cd terraform/modules/aws/s3

# Review variables
cat main.tf

# Apply S3 bucket configuration
terraform apply -target=module.s3_data
```

#### Step 30: Understanding IAM Roles and Policies
**Objective**: Create least-privilege IAM roles
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::my-bucket/*"
    }
  ]
}
```

#### Step 31: Creating Glue IAM Role
**Objective**: Set up permissions for Glue
```bash
# Apply IAM module
cd terraform/environments/dev
terraform apply -target=module.glue_role
```

#### Step 32: Deploying Redshift Cluster
**Objective**: Create Redshift data warehouse
```bash
# Set Redshift password
export TF_VAR_redshift_master_password='YourSecurePassword123!'

# Deploy Redshift
terraform apply -target=module.redshift
```

#### Step 33: Connecting to Redshift
**Objective**: Verify Redshift deployment
```bash
# Get Redshift endpoint
terraform output redshift_endpoint

# Connect using psql
psql -h <endpoint> -U admin -d devdb -p 5439
```

#### Step 34: Creating Database Schema
**Objective**: Set up tables in Redshift
```sql
-- Create target table
CREATE TABLE users (
    user_id INT PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
) DISTKEY(user_id) SORTKEY(user_id);

-- Create staging table
CREATE TABLE users_staging (LIKE users);
```

#### Step 35: Understanding Glue Data Catalog
**Objective**: Learn Glue metadata management
- Database: logical grouping of tables
- Tables: metadata about data location and schema
- Crawlers: automatic schema discovery
- Partitions: for efficient querying

#### Step 36: Creating Glue Database
**Objective**: Set up Glue catalog
```bash
# Deploy Glue database
terraform apply -target=module.glue
```

#### Step 37: Uploading Sample Data to S3
**Objective**: Prepare test data
```python
import boto3
import pandas as pd

# Create sample data
data = {
    'user_id': [1, 2, 3, 2],  # Note: ID 2 is duplicate
    'username': ['alice', 'bob', 'charlie', 'bob_updated'],
    'email': ['alice@example.com', 'bob@example.com', 
              'charlie@example.com', 'bob@newexample.com'],
    'updated_at': ['2024-01-01', '2024-01-01', '2024-01-01', '2024-01-02']
}

# Save to parquet
df = pd.DataFrame(data)
df.to_parquet('sample_data.parquet')

# Upload to S3
s3 = boto3.client('s3')
s3.upload_file('sample_data.parquet', 'your-bucket', 'raw/sample_data.parquet')
```

#### Step 38: Understanding the Core Python Modules
**Objective**: Review application architecture
- `core/database`: Database connection and query building
- `core/storage`: Cloud storage operations
- `core/processing`: ETL logic
- `core/config`: Configuration management
- `core/utils`: Logging and validation utilities

#### Step 39: Using the Database Connection Module
**Objective**: Connect to databases programmatically
```python
from src.python.core.database import get_connection

# Get Redshift connection
conn_params = {
    'host': 'your-cluster.redshift.amazonaws.com',
    'port': 5439,
    'database': 'devdb',
    'user': 'admin',
    'password': 'password'
}

with get_connection('redshift', conn_params) as conn:
    results = conn.execute_query("SELECT * FROM users LIMIT 10")
    print(results)
```

#### Step 40: Using the Storage Manager
**Objective**: Work with S3 storage
```python
from src.python.core.storage import get_storage_manager

# Initialize S3 manager
storage_config = {
    'bucket_name': 'your-bucket',
    'region': 'us-east-1'
}

storage = get_storage_manager('s3', storage_config)

# List files
files = storage.list_files('raw/')
print(f"Found {len(files)} files")

# Upload file
storage.upload_file('local_file.csv', 'raw/data.csv')
```

#### Step 41: Using the Query Builder
**Objective**: Build SQL queries programmatically
```python
from src.python.core.database import QueryBuilder

# Initialize query builder
qb = QueryBuilder('redshift')

# Build upsert query
upsert_sql = qb.build_upsert_query(
    target_table='users',
    staging_table='users_staging',
    primary_keys=['user_id'],
    columns=['user_id', 'username', 'email', 'updated_at']
)

print(upsert_sql)
```

#### Step 42: Understanding the ETL Processor
**Objective**: Learn the ETL workflow
```python
from src.python.core.processing import ETLProcessor

# Initialize processor
config = {'job_name': 'user_data_pipeline'}
processor = ETLProcessor(config)

# Define source
source_config = {
    'type': 's3',
    'bucket_name': 'your-bucket',
    'prefix': 'raw/'
}

# Define destination
dest_config = {
    'type': 'redshift',
    'connection': conn_params,
    'staging_table': 'users_staging',
    'target_table': 'users',
    'primary_keys': ['user_id'],
    'columns': ['user_id', 'username', 'email', 'updated_at']
}

# Run pipeline
processor.run(source_config, dest_config)
```

#### Step 43: Configuration Management
**Objective**: Use the config manager
```python
from src.python.core.config import get_config_manager

# Load configuration
config_mgr = get_config_manager(environment='dev')

# Get database config
db_config = config_mgr.get_database_config('redshift')
print(f"Redshift host: {db_config.get('host')}")

# Get storage config
storage_config = config_mgr.get_storage_config('s3')
print(f"S3 bucket: {storage_config.get('bucket_name')}")
```

#### Step 44: Setting Up Logging
**Objective**: Configure application logging
```python
from src.python.core.utils import setup_logging, get_logger

# Setup logging
setup_logging(level='INFO', log_file='app.log')

# Get logger
logger = get_logger(__name__)

# Log messages
logger.info("Application started")
logger.debug("Debug information")
logger.warning("Warning message")
```

#### Step 45: Data Validation
**Objective**: Validate data before processing
```python
from src.python.core.utils import DataValidator

# Define schema
schema = {
    'user_id': {'required': True, 'type': int},
    'username': {'required': True, 'type': str, 'min_length': 1},
    'email': {'required': True, 'type': str, 'pattern': r'.*@.*'}
}

# Validate record
record = {
    'user_id': 1,
    'username': 'alice',
    'email': 'alice@example.com'
}

try:
    DataValidator.validate_record(record, schema)
    logger.info("Record is valid")
except ValueError as e:
    logger.error(f"Validation failed: {e}")
```

#### Step 46: Creating a Glue Job Script
**Objective**: Deploy ETL job to Glue
```bash
# Upload Glue job script to S3
aws s3 cp src/python/glue/jobs/redshift_upsert_job.py \
    s3://your-bucket/scripts/redshift_upsert_job.py

# Create Glue job
aws glue create-job \
    --name redshift-upsert-job \
    --role arn:aws:iam::123456789012:role/GlueRole \
    --command "Name=glueetl,ScriptLocation=s3://your-bucket/scripts/redshift_upsert_job.py" \
    --glue-version "3.0"
```

#### Step 47: Running a Glue Job
**Objective**: Execute ETL job
```bash
# Start job run
aws glue start-job-run \
    --job-name redshift-upsert-job \
    --arguments \
        --S3_INPUT_PATH=s3://your-bucket/raw/ \
        --S3_STAGING_PATH=s3://your-bucket/staging/ \
        --REDSHIFT_CONNECTION=jdbc:redshift://cluster:5439/db \
        --TARGET_TABLE=users \
        --STAGING_TABLE=users_staging \
        --PRIMARY_KEYS=user_id \
        --TEMP_DIR=s3://your-bucket/temp/
```

#### Step 48: Monitoring Glue Jobs
**Objective**: Track job execution
```bash
# Get job runs
aws glue get-job-runs --job-name redshift-upsert-job

# Get specific run details
aws glue get-job-run \
    --job-name redshift-upsert-job \
    --run-id jr_xxx

# View CloudWatch logs
aws logs tail /aws-glue/jobs/output --follow
```

#### Step 49: Testing the Complete Pipeline
**Objective**: End-to-end pipeline test
```python
# 1. Upload test data
# 2. Run Glue job
# 3. Verify results in Redshift

# Query Redshift to check results
query = """
SELECT user_id, username, email, updated_at
FROM users
ORDER BY user_id
"""

with get_connection('redshift', conn_params) as conn:
    results = conn.execute_query(query)
    for row in results:
        print(row)

# Verify deduplication worked
# Should see only one record for user_id=2 with latest data
```

#### Step 50: Creating Documentation
**Objective**: Document your implementation
```markdown
# Data Pipeline Documentation

## Overview
This pipeline loads user data from S3, deduplicates it, and upserts into Redshift.

## Architecture
[Include architecture diagram]

## Setup Steps
1. Deploy infrastructure with Terraform
2. Upload data to S3
3. Run Glue job
4. Verify in Redshift

## Troubleshooting
- Check CloudWatch logs if job fails
- Verify IAM permissions
- Ensure Redshift cluster is accessible
```

