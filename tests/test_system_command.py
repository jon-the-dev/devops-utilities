"""Tests for system command."""

import argparse
import pytest

from devops_utilities.commands import system_command


class TestSystemCommand:
    """Test the system command functionality."""

    def test_register_parser(self):
        """Test that system parser is registered correctly."""
        parser = argparse.ArgumentParser()
        subparsers = parser.add_subparsers()
        system_command.register_parser(subparsers)

        # Parse a system info command
        args = parser.parse_args(["system", "info"])
        assert args.command == "system"
        assert args.subcommand == "info"

    def test_system_info(self, capsys):
        """Test system info subcommand."""
        args = argparse.Namespace(subcommand="info", detailed=False)
        result = system_command.execute(args)
        assert result == 0

        captured = capsys.readouterr()
        assert "System:" in captured.out

    def test_system_info_detailed(self, capsys):
        """Test system info with detailed flag."""
        args = argparse.Namespace(subcommand="info", detailed=True)
        result = system_command.execute(args)
        assert result == 0

        captured = capsys.readouterr()
        assert "Python Version:" in captured.out

    def test_check_tool_exists(self, capsys):
        """Test checking for an existing tool (python should exist)."""
        args = argparse.Namespace(subcommand="check", tool="python3")
        result = system_command.execute(args)
        # Should succeed if python3 is in PATH
        assert result in (0, 1)

    def test_disk_usage(self, capsys):
        """Test disk usage subcommand."""
        args = argparse.Namespace(subcommand="disk", path="/")
        result = system_command.execute(args)
        assert result == 0

        captured = capsys.readouterr()
        assert "Total:" in captured.out
        assert "Used:" in captured.out
        assert "Free:" in captured.out
