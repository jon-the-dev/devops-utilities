"""Docker management commands."""

import argparse
import subprocess
from typing import Any

from devops_utilities.core.logger import get_logger

logger = get_logger(__name__)


def register_parser(subparsers: Any) -> None:
    """
    Register the docker command parser.

    Args:
        subparsers: The subparsers object from argparse
    """
    parser = subparsers.add_parser(
        "docker",
        help="Docker management commands",
        description="Commands for Docker container and image management",
    )

    docker_subparsers = parser.add_subparsers(
        title="subcommands",
        description="Available docker subcommands",
        dest="subcommand",
        help="Subcommand to execute",
    )

    # List containers subcommand
    list_parser = docker_subparsers.add_parser(
        "list",
        help="List Docker containers",
    )
    list_parser.add_argument(
        "-a", "--all",
        action="store_true",
        help="Show all containers (default shows just running)",
    )

    # Cleanup subcommand
    cleanup_parser = docker_subparsers.add_parser(
        "cleanup",
        help="Clean up Docker resources",
    )
    cleanup_parser.add_argument(
        "--images",
        action="store_true",
        help="Remove dangling images",
    )
    cleanup_parser.add_argument(
        "--containers",
        action="store_true",
        help="Remove stopped containers",
    )
    cleanup_parser.add_argument(
        "--all",
        action="store_true",
        help="Clean up all resources",
    )

    # Stats subcommand
    stats_parser = docker_subparsers.add_parser(
        "stats",
        help="Display container resource usage statistics",
    )
    stats_parser.add_argument(
        "container",
        nargs="?",
        help="Container name or ID (optional, shows all if not specified)",
    )


def execute(args: argparse.Namespace) -> int:
    """
    Execute the docker command.

    Args:
        args: Parsed command-line arguments

    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    if not args.subcommand:
        logger.error("No subcommand specified for 'docker'")
        return 1

    if args.subcommand == "list":
        return _list_containers(args)
    elif args.subcommand == "cleanup":
        return _cleanup(args)
    elif args.subcommand == "stats":
        return _stats(args)
    else:
        logger.error(f"Unknown subcommand: {args.subcommand}")
        return 1


def _run_docker_command(cmd: list[str]) -> tuple[int, str, str]:
    """
    Run a docker command.

    Args:
        cmd: Command to execute as a list

    Returns:
        Tuple of (return_code, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False,
        )
        return result.returncode, result.stdout, result.stderr
    except FileNotFoundError:
        logger.error("Docker is not installed or not in PATH")
        return 1, "", "Docker not found"


def _list_containers(args: argparse.Namespace) -> int:
    """List Docker containers."""
    cmd = ["docker", "ps"]
    if args.all:
        cmd.append("-a")

    logger.info("Listing Docker containers...")
    returncode, stdout, stderr = _run_docker_command(cmd)

    if returncode == 0:
        print(stdout)
        return 0
    else:
        logger.error(f"Failed to list containers: {stderr}")
        return returncode


def _cleanup(args: argparse.Namespace) -> int:
    """Clean up Docker resources."""
    cleanup_all = args.all

    if args.containers or cleanup_all:
        logger.info("Removing stopped containers...")
        returncode, stdout, stderr = _run_docker_command(
            ["docker", "container", "prune", "-f"]
        )
        if returncode == 0:
            logger.info(f"Containers cleaned: {stdout.strip()}")
        else:
            logger.error(f"Failed to clean containers: {stderr}")
            return returncode

    if args.images or cleanup_all:
        logger.info("Removing dangling images...")
        returncode, stdout, stderr = _run_docker_command(
            ["docker", "image", "prune", "-f"]
        )
        if returncode == 0:
            logger.info(f"Images cleaned: {stdout.strip()}")
        else:
            logger.error(f"Failed to clean images: {stderr}")
            return returncode

    if not (args.containers or args.images or cleanup_all):
        logger.warning("No cleanup options specified. Use --containers, --images, or --all")
        return 1

    logger.info("Cleanup completed successfully")
    return 0


def _stats(args: argparse.Namespace) -> int:
    """Display container statistics."""
    cmd = ["docker", "stats", "--no-stream"]

    if args.container:
        cmd.append(args.container)

    logger.info("Fetching container statistics...")
    returncode, stdout, stderr = _run_docker_command(cmd)

    if returncode == 0:
        print(stdout)
        return 0
    else:
        logger.error(f"Failed to get stats: {stderr}")
        return returncode
