"""Pytest configuration and fixtures."""

import pytest
from pathlib import Path


@pytest.fixture
def temp_dir(tmp_path):
    """Provide a temporary directory for tests."""
    return tmp_path


@pytest.fixture
def sample_repo_path(tmp_path):
    """Provide a sample repository path."""
    repo_path = tmp_path / "sample_repo"
    repo_path.mkdir()
    return repo_path
