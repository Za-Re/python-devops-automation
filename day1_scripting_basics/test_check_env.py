import sys
from check_env import main

def test_no_env_provided_fails(monkeypatch, capsys):
    # Simulate no ENVIRONMENT var set
    monkeypatch.delenv('ENVIRONMENT', raising=False)
    # Simulate no --env flag
    monkeypatch.setattr(sys, 'argv', ['check_env.py'])

    result = main()

    captured = capsys.readouterr()
    assert result == 1
    assert "Error" in captured.out

def test_environment_var_used_as_fallback(monkeypatch, capsys):
    # Simulate ENVIRONMENT var set
    monkeypatch.setenv('ENVIRONMENT', 'staging')
    # Simulate no --env flag
    monkeypatch.setattr(sys, 'argv', ['check_env.py'])

    result = main()

    captured = capsys.readouterr()
    assert result == 0
    assert "Operating on environment: staging" in captured.out

def test_env_flag_used(monkeypatch, capsys):
    # Simulate no ENVIRONMENT var set
    monkeypatch.delenv('ENVIRONMENT', raising=False)
    # Simulate --env flag
    monkeypatch.setattr(sys, 'argv', ['check_env.py', '--env', 'prod'])

    result = main()

    captured = capsys.readouterr()
    assert result == 0
    assert "Operating on environment: prod" in captured.out

def test_verbose_shows_source(monkeypatch, capsys):
    # Simulate no ENVIRONMENT var set
    monkeypatch.delenv('ENVIRONMENT', raising=False)
    # Simulate --verbose flag
    monkeypatch.setattr(sys, 'argv', ['check_env.py', '--env', 'dev', '--verbose'])

    result = main()

    captured = capsys.readouterr()
    assert result == 0
    assert "command line argument" in captured.out
    assert "Operating on environment: dev" in captured.out