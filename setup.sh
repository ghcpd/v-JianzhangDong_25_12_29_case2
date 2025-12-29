#!/bin/bash
# setup.sh - Environment setup script for Linux/macOS

echo "Setting up Python environment..."

# Create virtual environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create logs directory
mkdir -p logs

echo "Environment setup complete!"
echo "Activate environment with: source venv/bin/activate"
echo "Run tests with: python auto_test.py"
