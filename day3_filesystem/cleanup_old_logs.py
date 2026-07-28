import sys
import argparse
from pathlib import Path
from datetime import datetime, timedelta


def parse_args():
    parser = argparse.ArgumentParser(description="Cleanup old log files.")
    parser.add_argument('--directory', type=str, required=True, help='Directory containing log files.')
    parser.add_argument('--days', type=int, required=True, help='Number of days to keep log files.')
    parser.add_argument('--pattern', type=str, default='*.log', help='Pattern to match log files (default: *.log).')
    parser.add_argument('--dry-run', action='store_true', help='Perform a dry run without deleting files.')
    return parser.parse_args()

def main():
    args = parse_args()
    log_dir = Path(args.directory)
    retention_days = args.days
    pattern = args.pattern
    dry_run = args.dry_run

    if not log_dir.is_dir():
        print(f"Error: {log_dir} is not a valid directory or doesn't exist.")
        return 1

    cutoff_date = datetime.now() - timedelta(days=retention_days)
    print(f"Cleaning up log files in {log_dir} older than {retention_days} days, before ({cutoff_date.strftime('%Y-%m-%d %H:%M:%S')})")

    number_of_old_files = 0
    number_of_deleted_files = 0
    number_of_not_deleted_files = 0
    for log_file in log_dir.glob(pattern):
        file_mod_time = datetime.fromtimestamp(log_file.stat().st_mtime)
        if file_mod_time < cutoff_date:
            number_of_old_files += 1
            if dry_run:
                print(f"[Dry Run] Would delete: {log_file}")
            else:
                try:
                    log_file.unlink()
                    print(f"Deleted: {log_file}")
                    number_of_deleted_files += 1
                except OSError as e:
                    print(f"Warning: could not delete {log_file}: {e}")
                    number_of_not_deleted_files += 1

    print("#" * 40)
    print("Summary:")
    if dry_run:
        print(f"[Dry Run] Total files that would be deleted: {number_of_old_files}")
    else:
        print(f"Total files deleted: {number_of_deleted_files}")
        print(f"Total files that could not be deleted: {number_of_not_deleted_files}. Please check warnings in logs.")
    
    if number_of_not_deleted_files > 0:
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())