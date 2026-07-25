#!/usr/bin/env python3

import sys
import os
import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Check environment variables.")
    parser.add_argument('--env', choices=['dev', 'staging', 'prod'], help='The name of the environment variable- dev, staging, prod.')
    parser.add_argument('--verbose', action='store_true', help='print environment variable source.')
    return parser.parse_args()

def main():
    args = parse_args()
    env_from_var = os.getenv('ENVIRONMENT')

    if args.env:
        env = args.env
    elif env_from_var:
        env = env_from_var
    else:
        print("Error: No environment variable provided. Use --env or set ENVIRONMENT.")
        return 1

    if args.verbose:
        source = 'command line argument' if args.env else 'ENVIRONMENT variable'
        print(f"Environment source: {source}")
    print(f"Operating on environment: {env}")
    return 0

if __name__ == '__main__':
    sys.exit(main())