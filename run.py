#!/usr/bin/env python3
"""
Convenience launcher for the Vibecoding Training Platform.
Equivalent to: uvicorn main:app --host 0.0.0.0 --port 10000 --reload
"""
import subprocess
import sys
import os

APP_DIR = os.path.join(os.path.dirname(__file__), "supervisor", "app")


def main():
    # Verify uvicorn is installed in the active environment
    try:
        import uvicorn
    except ImportError:
        print("=" * 80, file=sys.stderr)
        print("ERROR: dependencies are not installed in this Python environment!", file=sys.stderr)
        print(f"Active Python: {sys.executable}", file=sys.stderr)
        print("\nPlease run the following command to install the required packages:", file=sys.stderr)
        if os.name == "nt":
            print(f"    {sys.executable} -m pip install -e supervisor/", file=sys.stderr)
        else:
            print("    pip install -e supervisor/", file=sys.stderr)
        print("=" * 80, file=sys.stderr)
        sys.exit(1)

    cmd = [
        sys.executable, "-m", "uvicorn",
        "main:app",
        "--host", "0.0.0.0",
        "--port", "10000",
        "--reload",
    ]
    try:
        subprocess.run(cmd, cwd=APP_DIR, check=True)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

