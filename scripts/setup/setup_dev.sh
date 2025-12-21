#!/bin/bash
# Setup script for local development environment

set -e

echo "Setting up development environment..."

# Check Python version
echo "Checking Python version..."
python --version

# Create virtual environment
echo "Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Install package in development mode
echo "Installing package in development mode..."
pip install -e .

# Create necessary directories
echo "Creating directory structure..."
mkdir -p logs
mkdir -p tmp

# Setup pre-commit hooks
echo "Setting up pre-commit hooks..."
if command -v pre-commit &> /dev/null; then
    pre-commit install
else
    echo "pre-commit not found. Skipping hook installation."
fi

# Run tests
echo "Running tests..."
pytest

echo ""
echo "==================================="
echo "Development environment setup complete!"
echo "==================================="
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run tests:"
echo "  pytest"
echo ""
echo "To deploy infrastructure:"
echo "  ./scripts/deployment/deploy_aws.sh dev"
