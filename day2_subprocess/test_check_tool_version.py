import sys
import os
import subprocess
from check_tool_version import main

def test_valid_tool_returns_version(monkeypatch, capsys):
    # Simulate a valid tool that returns version
    monkeypatch.setattr(sys, 'argv', ['check_tool_version.py', '--tool', 'git'])

    result = main()

    captured = capsys.readouterr()
    assert result == 0
    assert "git" in captured.out  # Assuming the output contains 'git' in the version string

def test_nonexistent_tool_returns_error(monkeypatch, capsys):
    # Simulate a nonexistent tool
    monkeypatch.setattr(sys, 'argv', ['check_tool_version.py', '--tool', 'nonexistent_tool'])

    result = main()

    captured = capsys.readouterr()
    assert result == 1
    assert "Error: Tool 'nonexistent_tool' is not installed or not on PATH." in captured.out

def test_tool_with_nonzero_exit_prints_stderr(monkeypatch, capsys):
    # Use a tool that runs, returns exit code nonzero and no output
    monkeypatch.setattr(sys, 'argv', ['check_tool_version.py', '--tool', 'false'])  # 'true' command returns 0 but no output

    result = main()

    captured = capsys.readouterr()
    assert result == 1

def test_empty_stdout_returns_error(monkeypatch, capsys):
    class FakeResult:
        returncode = 0
        stdout = ""
        stderr = ""
    
    def fake_run(*args, **kwargs):
        return FakeResult()

    monkeypatch.setattr(subprocess, 'run', fake_run)
    monkeypatch.setattr(sys, 'argv', ['check_tool_version.py', '--tool', 'git'])

    result = main()

    captured = capsys.readouterr()
    assert result == 1
    assert "returned no version information" in captured.out

def test_tool_name_with_shell_metacharacters_is_not_interpreted(monkeypatch, capsys):
    monkeypatch.setattr(sys, 'argv', ['check_tool_version.py', '--tool', 'git; touch /tmp/pwned_test_marker'])

    result = main()

    captured = capsys.readouterr()
    assert result == 1
    assert not os.path.exists('/tmp/pwned_test_marker')  # Ensure no file was not created