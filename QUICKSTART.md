# Quick Start Guide

This is a quick reference for getting started with the multi-cloud data pipeline system.

## Prerequisites Checklist
- [ ] Python 3.8+ installed
- [ ] Terraform 1.0+ installed
- [ ] Git installed
- [ ] Cloud CLI configured (AWS/GCP/Azure)

## 5-Minute Quick Start

### 1. Clone and Setup (2 minutes)
```bash
# Clone repository
git clone https://github.com/iotda-ol/redshift-upsert-deduplication-using-glue-staging-tables-sql-merge.git
cd redshift-upsert-deduplication-using-glue-staging-tables-sql-merge

# Run automated setup
chmod +x scripts/setup/setup_dev.sh
./scripts/setup/setup_dev.sh
```

### 2. Configure Cloud Credentials (1 minute)
```bash
# AWS
aws configure
# Enter: Access Key, Secret Key, Region (us-east-1), Format (json)

# OR GCP
gcloud auth application-default login

# OR Azure
az login
```

### 3. Deploy Infrastructure (2 minutes)
```bash
# Deploy to AWS dev environment
chmod +x scripts/deployment/deploy_aws.sh
./scripts/deployment/deploy_aws.sh dev us-east-1
```

## Common Tasks

### Run Tests
```bash
source venv/bin/activate
pytest
```

### Use Python Modules
```python
from src.python.core.database import get_connection, QueryBuilder
from src.python.core.storage import get_storage_manager
from src.python.core.processing import ETLProcessor

# Your code here...
```

### Deploy to Different Environments
```bash
# Development
./scripts/deployment/deploy_aws.sh dev

# Production (requires approval)
./scripts/deployment/deploy_aws.sh prod
```

### View Documentation
- **Architecture**: `docs/diagrams/map-diagram-infra.md`
- **Beginner Guide**: `docs/manuals/100-step-guide-part1.md`
- **Advanced Guide**: `docs/manuals/100-step-guide-part2.md`
- **Project Overview**: `PROJECT_SUMMARY.md`

## Project Structure Overview

```
📦 Root
├── 📁 config/              # Environment configurations
├── 📁 docs/                # All documentation
│   ├── 📁 diagrams/        # Architecture diagrams
│   └── 📁 manuals/         # Step-by-step guides
├── 📁 scripts/             # Automation scripts
│   ├── 📁 deployment/      # Deployment automation
│   └── 📁 setup/           # Setup scripts
├── 📁 src/python/          # Python application
│   ├── 📁 core/            # Core modules
│   ├── 📁 glue/            # AWS Glue jobs
│   └── 📁 tests/           # Test suite
├── 📁 terraform/           # Infrastructure as Code
│   ├── 📁 modules/         # Reusable modules
│   └── 📁 environments/    # Environment configs
└── 📁 .github/workflows/   # CI/CD pipelines
```

## Key Files

| File | Purpose |
|------|---------|
| `README.md` | Complete project documentation |
| `PROJECT_SUMMARY.md` | Comprehensive project overview |
| `setup.py` | Package installation |
| `requirements.txt` | Python dependencies |
| `.github/workflows/ci-cd.yml` | CI/CD pipeline |

## Module Quick Reference

### Database Module
```python
from src.python.core.database import get_connection

conn = get_connection('redshift', {
    'host': 'cluster.redshift.amazonaws.com',
    'database': 'mydb',
    'user': 'admin',
    'password': 'pass'
})
```

### Storage Module
```python
from src.python.core.storage import get_storage_manager

storage = get_storage_manager('s3', {
    'bucket_name': 'my-bucket',
    'region': 'us-east-1'
})
storage.upload_file('local.csv', 'remote/data.csv')
```

### ETL Module
```python
from src.python.core.processing import ETLProcessor

processor = ETLProcessor({'job_name': 'my-job'})
processor.run(source_config, destination_config)
```

## Troubleshooting

### Issue: Python dependencies not installed
```bash
pip install -r requirements.txt
```

### Issue: Terraform not initialized
```bash
cd terraform/environments/dev
terraform init
```

### Issue: AWS credentials not configured
```bash
aws configure
# or
export AWS_ACCESS_KEY_ID=your-key
export AWS_SECRET_ACCESS_KEY=your-secret
```

### Issue: Tests failing
```bash
# Ensure virtual environment is activated
source venv/bin/activate
# Install test dependencies
pip install pytest pytest-cov
# Run tests
pytest -v
```

## Next Steps

1. **Beginners**: Start with `docs/manuals/100-step-guide-part1.md`
2. **Intermediate**: Review architecture in `docs/diagrams/map-diagram-infra.md`
3. **Advanced**: Study `docs/manuals/100-step-guide-part2.md`
4. **Developers**: Explore `src/python/core/` modules
5. **DevOps**: Review `terraform/` and `.github/workflows/`

## Getting Help

- 📖 Read the documentation in `docs/`
- 🔍 Check `PROJECT_SUMMARY.md` for overview
- 💬 Open an issue on GitHub
- 📧 Contact the maintainers

## Quick Commands Reference

```bash
# Setup
./scripts/setup/setup_dev.sh

# Test
pytest

# Deploy
./scripts/deployment/deploy_aws.sh dev

# Format code
black src/python

# Lint code
flake8 src/python

# Validate Terraform
cd terraform/environments/dev && terraform validate
```

---

**Ready to build? Start with step 1 of the 100-step guide!**
