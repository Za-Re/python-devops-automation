import os
import sys
from cleanup_old_logs import main
from datetime import datetime, timedelta
from pathlib import Path

def make_file(file_path, days_old=0):
    file_path.write_text("Log content")
    if days_old > 0:
        old_time = datetime.now() - timedelta(days=days_old)
        os.utime(file_path, (old_time.timestamp(), old_time.timestamp()))

def test_old_files_deleted_new_files_kept(tmp_path, monkeypatch, capsys):
    # Create a temporary directory with log files
    log_dir = tmp_path / "logs"
    log_dir.mkdir()

    # Create files
    old_log = log_dir / "old.log"
    make_file(old_log, days_old=10)
    new_log = log_dir / "new.log"
    make_file(new_log)
        
    # Simulate cleanup script in dry-run mode
    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', str(log_dir), '--days', '7'])

    result = main()

    captured = capsys.readouterr()
    
    assert result == 0
    assert "Total files deleted: 1" in captured.out
    assert not old_log.exists()  # Old log is deleted
    assert new_log.exists()  # New log should still exist

def test_dry_run_does_not_delete(tmp_path, monkeypatch, capsys):
    # Create a temporary directory with log files
    log_dir = tmp_path / "logs"
    log_dir.mkdir()
    
    # Create files
    old_log = log_dir / "old.log"
    make_file(old_log, days_old=10)
    new_log = log_dir / "new.log"
    make_file(new_log)
    
    # Simulate cleanup script in dry-run mode
    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', str(log_dir), '--days', '7', '--dry-run'])

    result = main()

    captured = capsys.readouterr()
    
    assert result == 0
    assert "[Dry Run] Would delete" in captured.out
    assert old_log.exists()
    assert new_log.exists()

def test_no_matching_files_is_not_an_error(tmp_path, monkeypatch, capsys):
    # Create a temporary directory with no log files
    log_dir = tmp_path / "logs"
    log_dir.mkdir()
    
    # Simulate cleanup script with no matching files
    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', str(log_dir), '--days', '7'])

    result = main()

    captured = capsys.readouterr()
    
    assert result == 0
    assert "Total files deleted: 0" in captured.out

def test_nonexistent_directory_returns_error(monkeypatch, capsys):
    # Simulate cleanup script with a non-existent directory
    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', '/nonexistent/directory', '--days', '7'])

    result = main()

    captured = capsys.readouterr()
    
    assert result == 1
    assert "is not a valid directory or doesn't exist" in captured.out

def test_pattern_filters_correctly(tmp_path, monkeypatch, capsys):
    # Create a temporary directory with log files
    log_dir = tmp_path / "logs"
    log_dir.mkdir()

    # Create files
    old_log = log_dir / "old.log"
    make_file(old_log, days_old=10)
    old_txt = log_dir / "old.txt"
    make_file(old_txt, days_old=10)
    
    # Simulate cleanup script with a specific pattern
    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', str(log_dir), '--days', '7', '--pattern', '*.txt'])

    result = main()

    captured = capsys.readouterr()
    
    assert result == 0
    assert "Total files deleted: 1" in captured.out
    assert not old_txt.exists()  # Old txt is deleted
    assert old_log.exists()  # Old log should still exist since it doesn't match the pattern

def test_summary_counts_are_correct(tmp_path, monkeypatch, capsys):
    # Create a temporary directory with log files
    log_dir = tmp_path / "logs"
    log_dir.mkdir()

    # Create files
    old_log1 = log_dir / "old1.log"
    make_file(old_log1, days_old=10)
    old_log2 = log_dir / "old2.log"
    make_file(old_log2, days_old=10)
    new_log = log_dir / "new.log"
    make_file(new_log)
    
    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', str(log_dir), '--days', '7'])

    result = main()

    captured = capsys.readouterr()
    
    assert result == 0
    assert "Total files deleted: 2" in captured.out
    assert not old_log1.exists()
    assert not old_log2.exists()
    assert new_log.exists()

def test_failed_deletion_does_not_crash_and_sets_exit_code(tmp_path, monkeypatch, capsys):
    log_dir = tmp_path / "logs"
    log_dir.mkdir()

    old_log = log_dir / "old.log"
    make_file(old_log, days_old=10)

    def fake_unlink(self):
        raise PermissionError("simulated permission failure")

    monkeypatch.setattr(Path, 'unlink', fake_unlink)

    monkeypatch.setattr(sys, 'argv', ['cleanup_old_logs.py', '--directory', str(log_dir), '--days', '7'])

    result = main()

    captured = capsys.readouterr()

    assert result == 1
    assert "could not delete" in captured.out
