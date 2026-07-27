import sys
import subprocess
import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Check tool version.")
    parser.add_argument('--tool', required=True, help='The name of the tool to check version.')
    return parser.parse_args()

def main():
    args = parse_args()
    try:
        result = subprocess.run(
            [args.tool, '--version'], # Use subprocess.run with list instead of string with shell=True to avoid shell injection vulnerabilities
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print(result.stderr)
            return 1
        if not result.stdout:
            print(f"Error: Tool '{args.tool}' returned no version information.")
            return 1
        
        print(result.stdout.splitlines()[0]) # Print first line of the version output
        return 0
    except FileNotFoundError:
        print(f"Error: Tool '{args.tool}' is not installed or not on PATH.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
