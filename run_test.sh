#!/bin/bash
# run_test.sh - Test script for Linux/macOS

set -e

echo "Running tests on Linux/macOS..."

# Activate virtual environment if it exists
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# Set test environment variable
export TEST_PASSWORD="test_secure_password"

# Run pytest
echo "Running pytest..."
pytest -v app/ 2>&1

echo "Tests completed successfully!"
