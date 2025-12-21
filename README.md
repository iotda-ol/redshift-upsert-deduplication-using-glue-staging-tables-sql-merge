# Multi-Cloud Data Pipeline - Redshift Upsert & Deduplication

A comprehensive, production-ready multi-cloud data pipeline system supporting AWS, GCP, and Azure. This project demonstrates best practices for building scalable, maintainable data infrastructure with proper upsert and deduplication patterns.

## 🌟 Features

- **Multi-Cloud Support**: Universal architecture working seamlessly across AWS, GCP, and Azure
- **Upsert Pattern**: Idempotent data loading with staging tables and SQL MERGE operations
- **Deduplication**: Automatic duplicate record removal using window functions
- **Infrastructure as Code**: Complete Terraform modules for all cloud providers
- **Modular Python Application**: Well-structured, reusable Python codebase
- **Comprehensive Documentation**: 100-step guide from novice to expert
- **Production Ready**: Security, monitoring, testing, and CI/CD included

## 📁 Project Structure

```
├── config/                          # Environment configurations
│   ├── dev.json
│   └── prod.json
├── docs/                            # Documentation
│   ├── diagrams/                    # Architecture diagrams
│   │   └── map-diagram-infra.md     # Complete infrastructure map
│   └── manuals/                     # Step-by-step guides
│       ├── 100-step-guide-part1.md  # Steps 1-50 (Beginner/Intermediate)
│       └── 100-step-guide-part2.md  # Steps 51-100 (Advanced/Expert)
├── scripts/                         # Utility scripts
│   ├── deployment/                  # Deployment automation
│   ├── maintenance/                 # Maintenance scripts
│   └── setup/                       # Setup scripts
├── src/python/                      # Python application code
│   ├── core/                        # Core modules
│   │   ├── database/                # Database connections and queries
│   │   │   ├── connection.py
│   │   │   └── query_builder.py
│   │   ├── storage/                 # Cloud storage managers
│   │   │   └── manager.py
│   │   ├── processing/              # ETL logic
│   │   │   └── etl.py
│   │   ├── config/                  # Configuration management
│   │   │   └── manager.py
│   │   └── utils/                   # Utilities
│   │       ├── logging.py
│   │       └── validation.py
│   ├── glue/                        # AWS Glue specific code
│   │   ├── jobs/                    # Glue job scripts
│   │   │   └── redshift_upsert_job.py
│   │   ├── scripts/                 # Helper scripts
│   │   └── transforms/              # Transformation functions
│   │       └── data_transforms.py
│   └── tests/                       # Test suite
│       ├── test_database.py
│       └── test_query_builder.py
└── terraform/                       # Infrastructure as Code
    ├── modules/                     # Reusable Terraform modules
    │   ├── aws/                     # AWS-specific modules
    │   │   ├── redshift/
    │   │   ├── glue/
    │   │   ├── s3/
    │   │   ├── iam/
    │   │   └── vpc/
    │   ├── gcp/                     # GCP-specific modules
    │   │   ├── bigquery/
    │   │   ├── storage/
    │   │   └── iam/
    │   ├── azure/                   # Azure-specific modules
    │   │   ├── synapse/
    │   │   └── storage/
    │   └── shared/                  # Cross-cloud modules
    │       ├── monitoring/
    │       └── security/
    └── environments/                # Environment configurations
        ├── dev/
        ├── staging/
        └── prod/
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Terraform 1.0+
- AWS/GCP/Azure CLI configured
- Git

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/iotda-ol/redshift-upsert-deduplication-using-glue-staging-tables-sql-merge.git
cd redshift-upsert-deduplication-using-glue-staging-tables-sql-merge
```

2. **Set up Python environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3. **Install the package**:
```bash
pip install -e .
```

4. **Configure cloud credentials**:
```bash
# AWS
aws configure

# GCP
gcloud auth application-default login

# Azure
az login
```

5. **Deploy infrastructure** (AWS example):
```bash
cd terraform/environments/dev
terraform init
terraform plan
terraform apply
```

## 📖 Documentation

### Complete Guide
- **[100-Step Guide Part 1](docs/manuals/100-step-guide-part1.md)**: Steps 1-50 (Beginner to Intermediate)
- **[100-Step Guide Part 2](docs/manuals/100-step-guide-part2.md)**: Steps 51-100 (Advanced to Expert)

### Architecture
- **[Infrastructure Diagram](docs/diagrams/map-diagram-infra.md)**: Complete multi-cloud architecture visualization

## 💡 Usage Examples

### Using the Database Module

```python
from src.python.core.database import get_connection, QueryBuilder

# Connect to Redshift
conn_params = {
    'host': 'your-cluster.redshift.amazonaws.com',
    'port': 5439,
    'database': 'mydb',
    'user': 'admin',
    'password': 'password'
}

with get_connection('redshift', conn_params) as conn:
    # Execute query
    results = conn.execute_query("SELECT * FROM users LIMIT 10")
    print(results)

# Build upsert query
qb = QueryBuilder('redshift')
upsert_sql = qb.build_upsert_query(
    target_table='users',
    staging_table='users_staging',
    primary_keys=['user_id'],
    columns=['user_id', 'name', 'email']
)
```

### Using the Storage Manager

```python
from src.python.core.storage import get_storage_manager

# S3 storage
storage = get_storage_manager('s3', {
    'bucket_name': 'my-bucket',
    'region': 'us-east-1'
})

# Upload file
storage.upload_file('local_data.csv', 'raw/data.csv')

# List files
files = storage.list_files('raw/')
print(f"Found {len(files)} files")
```

### Running ETL Pipeline

```python
from src.python.core.processing import ETLProcessor

processor = ETLProcessor({'job_name': 'user_pipeline'})

source = {
    'type': 's3',
    'bucket_name': 'my-bucket',
    'prefix': 'raw/'
}

destination = {
    'type': 'redshift',
    'connection': conn_params,
    'staging_table': 'users_staging',
    'target_table': 'users',
    'primary_keys': ['user_id'],
    'columns': ['user_id', 'name', 'email', 'updated_at']
}

processor.run(source, destination)
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/python/core

# Run specific test file
pytest src/python/tests/test_database.py
```

## 🏗️ Infrastructure

### AWS Resources
- Amazon S3 for data lake storage
- AWS Glue for ETL processing
- Amazon Redshift for data warehouse
- IAM roles and policies
- VPC and networking

### GCP Resources
- Cloud Storage for data lake
- BigQuery for data warehouse
- Cloud IAM for security
- Dataflow for data processing

### Azure Resources
- Blob Storage for data lake
- Azure Synapse Analytics
- Azure Data Factory
- Azure Active Directory

## 🔒 Security Best Practices

- Encryption at rest and in transit
- Least privilege IAM policies
- Secrets management with AWS Secrets Manager/GCP Secret Manager
- VPC isolation
- Audit logging enabled

## 📊 Monitoring

- CloudWatch/Stackdriver/Azure Monitor integration
- Custom metrics for data quality
- Alert configuration for failures
- Performance tracking

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- AWS Glue documentation
- Terraform best practices
- Data warehouse design patterns
- DEA-C01 certification materials

## 📞 Support

For questions and support, please open an issue in the GitHub repository.

---

**Built with ❤️ for the data engineering community**
