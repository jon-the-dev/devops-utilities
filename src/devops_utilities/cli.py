"""Command-line interface for devops-utilities."""

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from devops_utilities import __version__
from devops_utilities.core.logger import setup_logging, get_logger
from devops_utilities.commands import (
    system_command,
    docker_command,
    git_command,
)


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.

    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        prog="devops-utilities",
        description="A collection of utilities for DevOps tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        default="INFO",
        help="Set the logging level (default: INFO)",
    )

    parser.add_argument(
        "--log-file",
        type=Path,
        help="Path to log file (optional)",
    )

    # Create subparsers for commands
    subparsers = parser.add_subparsers(
        title="commands",
        description="Available commands",
        dest="command",
        help="Command to execute",
    )

    # Register command parsers
    system_command.register_parser(subparsers)
    docker_command.register_parser(subparsers)
    git_command.register_parser(subparsers)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """
    Main entry point for the CLI application.

    Args:
        argv: Command-line arguments (defaults to sys.argv)

    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    parser = create_parser()
    args = parser.parse_args(argv)

    # Setup logging
    setup_logging(level=args.log_level, log_file=args.log_file)
    logger = get_logger(__name__)

    logger.debug(f"Parsed arguments: {args}")

    # Handle case where no command is specified
    if not args.command:
        parser.print_help()
        return 1

    # Execute the command
    try:
        # Each command module should have an 'execute' function
        if args.command == "system":
            return system_command.execute(args)
        elif args.command == "docker":
            return docker_command.execute(args)
        elif args.command == "git":
            return git_command.execute(args)
        else:
            logger.error(f"Unknown command: {args.command}")
            return 1

    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        return 130
    except Exception as e:
        logger.exception(f"An error occurred: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
