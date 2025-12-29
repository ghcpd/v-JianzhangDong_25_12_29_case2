# Project README

## Overview

This project is a simple Python application with user registration, login, and post creation functionalities. All technical debt issues have been identified and fixed. The following files have been generated or updated for environment replication and automated testing:

- `report.json`: A JSON file detailing all identified technical debt issues, their locations, original code, updated code, and fix explanations.
- `requirements.txt`: Updated Python dependencies, including pytest for testing.
- `Dockerfile`: Docker configuration for containerized environment setup.
- `setup.sh`: Bash script for setting up the environment on Linux/macOS.
- `run_test.sh`: Bash script to run tests on Linux/macOS.
- `run_test.bat`: Batch script to run tests on Windows.
- `auto_test.py`: Python script that automatically detects the environment (Windows/Linux/Docker) and runs the appropriate test script, logging results to `logs/test_run.log`.
- `logs/test_run.log`: Log file containing test execution output, timestamp, and final status (TEST PASSED or TEST FAILED).

## Step-by-Step Instructions to Set Up the Environment

1. **Clone or Navigate to the Project Directory**:
   - Ensure you are in the root directory of the project where `requirements.txt` and other files are located.

2. **Set Up Dependencies**:
   - **Linux/macOS**: Run the setup script:
     ```
     ./setup.sh
     ```
     This will install all required Python packages using pip.
   - **Windows**: Install dependencies manually:
     ```
     pip install -r requirements.txt
     ```
   - **Docker**: Build the Docker image:
     ```
     docker build -t myapp .
     ```
     Then run the container:
     ```
     docker run myapp
     ```
     The container will automatically run the tests.

## How to Run the Test Scripts

- **Linux/macOS**: Execute the test runner script:
  ```
  ./run_test.sh
  ```
  This runs pytest on the `app/` directory.

- **Windows**: Execute the batch script:
  ```
  run_test.bat
  ```
  This runs pytest on the `app/` directory.

- **Automatic Environment Detection**: Use the auto test script:
  ```
  python auto_test.py
  ```
  This script detects whether you are on Windows, Linux/macOS, or inside a Docker container, runs the appropriate test command, captures the output, and logs it to `logs/test_run.log`.

## How to Check Logs and Interpret Results

- **Viewing Logs**:
  - **Linux/macOS**: `cat logs/test_run.log`
  - **Windows**: `type logs\test_run.log`

- **Interpreting the Log**:
  - The log starts with a timestamp in ISO format.
  - Followed by the full output of the test execution (stdout and stderr).
  - Ends with either `TEST PASSED` or `TEST FAILED`.
  - `TEST PASSED` indicates all tests succeeded (exit code 0).
  - `TEST FAILED` indicates some tests failed or an error occurred (non-zero exit code).
  - Review the output for details on which tests passed or failed.