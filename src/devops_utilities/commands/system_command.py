"""System management commands."""

import argparse
import platform
import shutil
from typing import Any

from devops_utilities.core.logger import get_logger

logger = get_logger(__name__)


def register_parser(subparsers: Any) -> None:
    """
    Register the system command parser.

    Args:
        subparsers: The subparsers object from argparse
    """
    parser = subparsers.add_parser(
        "system",
        help="System management commands",
        description="Commands for system information and management",
    )

    system_subparsers = parser.add_subparsers(
        title="subcommands",
        description="Available system subcommands",
        dest="subcommand",
        help="Subcommand to execute",
    )

    # Info subcommand
    info_parser = system_subparsers.add_parser(
        "info",
        help="Display system information",
    )
    info_parser.add_argument(
        "--detailed",
        action="store_true",
        help="Show detailed system information",
    )

    # Check subcommand
    check_parser = system_subparsers.add_parser(
        "check",
        help="Check if a command/tool is available",
    )
    check_parser.add_argument(
        "tool",
        help="Name of the tool to check",
    )

    # Disk subcommand
    disk_parser = system_subparsers.add_parser(
        "disk",
        help="Display disk usage information",
    )
    disk_parser.add_argument(
        "path",
        nargs="?",
        default="/",
        help="Path to check disk usage for (default: /)",
    )


def execute(args: argparse.Namespace) -> int:
    """
    Execute the system command.

    Args:
        args: Parsed command-line arguments

    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    if not args.subcommand:
        logger.error("No subcommand specified for 'system'")
        return 1

    if args.subcommand == "info":
        return _system_info(args)
    elif args.subcommand == "check":
        return _check_tool(args)
    elif args.subcommand == "disk":
        return _disk_usage(args)
    else:
        logger.error(f"Unknown subcommand: {args.subcommand}")
        return 1


def _system_info(args: argparse.Namespace) -> int:
    """Display system information."""
    logger.info("System Information:")
    print(f"System: {platform.system()}")
    print(f"Release: {platform.release()}")
    print(f"Version: {platform.version()}")
    print(f"Machine: {platform.machine()}")
    print(f"Processor: {platform.processor()}")

    if args.detailed:
        print(f"Python Version: {platform.python_version()}")
        print(f"Platform: {platform.platform()}")
        print(f"Node: {platform.node()}")

    return 0


def _check_tool(args: argparse.Namespace) -> int:
    """Check if a tool is available."""
    tool_path = shutil.which(args.tool)

    if tool_path:
        logger.info(f"✓ {args.tool} is available at: {tool_path}")
        return 0
    else:
        logger.warning(f"✗ {args.tool} is not available in PATH")
        return 1


def _disk_usage(args: argparse.Namespace) -> int:
    """Display disk usage information."""
    try:
        usage = shutil.disk_usage(args.path)
        total_gb = usage.total / (1024**3)
        used_gb = usage.used / (1024**3)
        free_gb = usage.free / (1024**3)
        percent = (usage.used / usage.total) * 100

        logger.info(f"Disk usage for: {args.path}")
        print(f"Total: {total_gb:.2f} GB")
        print(f"Used: {used_gb:.2f} GB ({percent:.1f}%)")
        print(f"Free: {free_gb:.2f} GB")

        return 0
    except Exception as e:
        logger.error(f"Failed to get disk usage: {e}")
        return 1
