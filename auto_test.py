import os
import subprocess
import sys
from datetime import datetime

def detect_environment():
    if os.name == 'nt':
        return 'windows'
    elif os.path.exists('/.dockerenv'):
        return 'docker'
    else:
        return 'linux'

def run_tests(env):
    if env == 'windows':
        script = 'run_test.bat'
    elif env == 'docker':
        # In Docker, run pytest directly
        script = None
        cmd = [sys.executable, '-m', 'pytest', 'app/']
    else:
        script = 'run_test.sh'

    if script:
        cmd = [script]

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(__file__))
        output = result.stdout + result.stderr
        success = result.returncode == 0
    except Exception as e:
        output = str(e)
        success = False

    return output, success

def main():
    env = detect_environment()
    output, success = run_tests(env)

    # Create logs directory if not exists
    os.makedirs('logs', exist_ok=True)

    timestamp = datetime.now().isoformat()
    status = 'TEST PASSED' if success else 'TEST FAILED'

    log_content = f"{timestamp}\n{output}\n{status}\n"

    with open('logs/test_run.log', 'w') as f:
        f.write(log_content)

    print(log_content)

if __name__ == '__main__':
    main()