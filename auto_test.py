#!/usr/bin/env python3
"""
auto_test.py - Automatic test execution script with environment detection.

This script:
1. Detects the current environment (Windows/Linux/Docker)
2. Runs the corresponding test script
3. Logs results with timestamps to logs/test_run.log
4. Determines success/failure based on exit codes
"""

import os
import sys
import platform
import subprocess
import datetime
from pathlib import Path
from typing import Tuple


def get_environment() -> str:
    """
    Detect the current environment.
    
    Returns:
        str: 'windows', 'linux', 'docker', or 'unknown'
    """
    # Check if running in Docker
    if os.path.exists("/.dockerenv"):
        return "docker"
    
    # Check OS
    system = platform.system()
    if system == "Windows":
        return "windows"
    elif system in ("Linux", "Darwin"):
        return "linux"
    else:
        return "unknown"


def setup_logging() -> Path:
    """
    Set up logging directory and file.
    
    Returns:
        Path: Path to the log file
    """
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    log_file = logs_dir / "test_run.log"
    return log_file


def log_message(log_file: Path, message: str) -> None:
    """
    Log a message with timestamp.
    
    Args:
        log_file: Path to log file
        message: Message to log
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}"
    
    print(log_entry)
    
    with open(log_file, "a") as f:
        f.write(log_entry + "\n")


def run_tests_linux(log_file: Path) -> Tuple[bool, int]:
    """
    Run tests on Linux/macOS.
    
    Args:
        log_file: Path to log file
        
    Returns:
        Tuple of (success: bool, exit_code: int)
    """
    log_message(log_file, "Detected environment: Linux/macOS")
    log_message(log_file, "Running setup.sh...")
    
    # Make setup.sh executable
    setup_script = Path("setup.sh")
    if setup_script.exists():
        os.chmod(setup_script, 0o755)
    
    # Run setup
    try:
        result = subprocess.run(
            ["bash", "setup.sh"],
            capture_output=True,
            text=True,
            timeout=300
        )
        if result.stdout:
            log_message(log_file, f"Setup output: {result.stdout}")
    except Exception as e:
        log_message(log_file, f"Warning: Setup script error: {e}")
    
    # Run tests
    log_message(log_file, "Running tests with run_test.sh...")
    
    test_script = Path("run_test.sh")
    if test_script.exists():
        os.chmod(test_script, 0o755)
    
    try:
        result = subprocess.run(
            ["bash", "run_test.sh"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.stdout:
            log_message(log_file, f"Test output:\n{result.stdout}")
        if result.stderr:
            log_message(log_file, f"Test errors:\n{result.stderr}")
        
        success = result.returncode == 0
        return success, result.returncode
    except subprocess.TimeoutExpired:
        log_message(log_file, "ERROR: Test script timed out")
        return False, 1
    except Exception as e:
        log_message(log_file, f"ERROR: Failed to run test script: {e}")
        return False, 1


def run_tests_windows(log_file: Path) -> Tuple[bool, int]:
    """
    Run tests on Windows.
    
    Args:
        log_file: Path to log file
        
    Returns:
        Tuple of (success: bool, exit_code: int)
    """
    log_message(log_file, "Detected environment: Windows")
    log_message(log_file, "Setting up environment...")
    
    # Create virtual environment if needed
    venv_path = Path("venv")
    if not venv_path.exists():
        log_message(log_file, "Creating virtual environment...")
        try:
            result = subprocess.run(
                [sys.executable, "-m", "venv", "venv"],
                capture_output=True,
                text=True,
                timeout=300
            )
            if result.returncode != 0:
                log_message(log_file, f"Warning: venv creation issues: {result.stderr}")
        except Exception as e:
            log_message(log_file, f"Warning: venv creation error: {e}")
    
    # Install requirements
    log_message(log_file, "Installing dependencies...")
    try:
        pip_exe = venv_path / "Scripts" / "pip.exe"
        if not pip_exe.exists():
            pip_exe = sys.executable.replace("python.exe", "pip.exe")
        
        result = subprocess.run(
            [str(pip_exe), "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True,
            timeout=300
        )
    except Exception as e:
        log_message(log_file, f"Warning: pip install error: {e}")
    
    # Run tests
    log_message(log_file, "Running tests with run_test.bat...")
    
    try:
        # Set environment variable
        env = os.environ.copy()
        env["TEST_PASSWORD"] = "test_secure_password"
        
        result = subprocess.run(
            ["cmd", "/c", "run_test.bat"],
            capture_output=True,
            text=True,
            timeout=300,
            env=env
        )
        
        if result.stdout:
            log_message(log_file, f"Test output:\n{result.stdout}")
        if result.stderr:
            log_message(log_file, f"Test errors:\n{result.stderr}")
        
        success = result.returncode == 0
        return success, result.returncode
    except subprocess.TimeoutExpired:
        log_message(log_file, "ERROR: Test script timed out")
        return False, 1
    except Exception as e:
        log_message(log_file, f"ERROR: Failed to run test script: {e}")
        return False, 1


def run_tests_docker(log_file: Path) -> Tuple[bool, int]:
    """
    Run tests in Docker environment.
    
    Args:
        log_file: Path to log file
        
    Returns:
        Tuple of (success: bool, exit_code: int)
    """
    log_message(log_file, "Detected environment: Docker")
    log_message(log_file, "Running tests in Docker container...")
    
    # In Docker, we run pytest directly
    import os
    os.environ["TEST_PASSWORD"] = "test_secure_password"
    
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-v", "app/"],
            capture_output=True,
            text=True,
            timeout=300
        )
        
        if result.stdout:
            log_message(log_file, f"Test output:\n{result.stdout}")
        if result.stderr:
            log_message(log_file, f"Test errors:\n{result.stderr}")
        
        success = result.returncode == 0
        return success, result.returncode
    except subprocess.TimeoutExpired:
        log_message(log_file, "ERROR: Test script timed out")
        return False, 1
    except Exception as e:
        log_message(log_file, f"ERROR: Failed to run tests: {e}")
        return False, 1


def main():
    """Main function to run tests with environment detection."""
    # Setup logging
    log_file = setup_logging()
    
    # Clear previous log
    if log_file.exists():
        log_file.unlink()
    
    log_message(log_file, "=" * 60)
    log_message(log_file, "Starting automated test execution")
    log_message(log_file, f"System: {platform.system()} {platform.release()}")
    log_message(log_file, "=" * 60)
    
    # Detect environment
    environment = get_environment()
    log_message(log_file, f"Detected environment type: {environment}")
    
    # Run appropriate tests
    success = False
    exit_code = 1
    
    if environment == "windows":
        success, exit_code = run_tests_windows(log_file)
    elif environment in ("linux", "docker"):
        if environment == "docker":
            success, exit_code = run_tests_docker(log_file)
        else:
            success, exit_code = run_tests_linux(log_file)
    else:
        log_message(log_file, "ERROR: Unknown environment, trying generic approach...")
        # Try pytest directly
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pytest", "-v", "app/"],
                capture_output=True,
                text=True,
                timeout=300
            )
            if result.stdout:
                log_message(log_file, f"Test output:\n{result.stdout}")
            if result.stderr:
                log_message(log_file, f"Test errors:\n{result.stderr}")
            success = result.returncode == 0
            exit_code = result.returncode
        except Exception as e:
            log_message(log_file, f"ERROR: Failed to run tests: {e}")
            success = False
            exit_code = 1
    
    # Log final status
    log_message(log_file, "=" * 60)
    if success:
        log_message(log_file, "TEST PASSED")
    else:
        log_message(log_file, "TEST FAILED")
    log_message(log_file, "=" * 60)
    
    # Return appropriate exit code
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
