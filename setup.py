#!/usr/bin/env python3
"""
Setup script for the multi-cloud data pipeline package
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="redshift-upsert-deduplication",
    version="1.0.0",
    author="Data Engineering Team",
    author_email="data-eng@example.com",
    description="Multi-cloud data pipeline with upsert and deduplication capabilities",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/iotda-ol/redshift-upsert-deduplication-using-glue-staging-tables-sql-merge",
    packages=find_packages(where="src/python"),
    package_dir={"": "src/python"},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Build Tools",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=3.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
        ],
        "aws": [
            "boto3>=1.26.0",
            "awswrangler>=2.16.0",
        ],
        "gcp": [
            "google-cloud-storage>=2.5.0",
            "google-cloud-bigquery>=3.3.0",
        ],
        "azure": [
            "azure-storage-blob>=12.14.0",
            "azure-identity>=1.12.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "data-pipeline=core.cli:main",
        ],
    },
)
