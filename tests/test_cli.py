"""Tests for CLI functionality."""

import pytest
from devops_utilities.cli import create_parser, main


class TestCLI:
    """Test the CLI interface."""

    def test_create_parser(self):
        """Test that parser is created successfully."""
        parser = create_parser()
        assert parser is not None
        assert parser.prog == "devops-utilities"

    def test_version_argument(self, capsys):
        """Test --version argument."""
        with pytest.raises(SystemExit) as exc_info:
            main(["--version"])
        assert exc_info.value.code == 0

    def test_no_command(self, capsys):
        """Test behavior when no command is provided."""
        result = main([])
        assert result == 1

    def test_help_argument(self, capsys):
        """Test --help argument."""
        with pytest.raises(SystemExit) as exc_info:
            main(["--help"])
        assert exc_info.value.code == 0

    def test_log_level_argument(self):
        """Test --log-level argument."""
        parser = create_parser()
        args = parser.parse_args(["--log-level", "DEBUG", "system", "info"])
        assert args.log_level == "DEBUG"
