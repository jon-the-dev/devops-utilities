"""Git repository management commands."""

import argparse
import subprocess
from pathlib import Path
from typing import Any

from devops_utilities.core.logger import get_logger

logger = get_logger(__name__)


def register_parser(subparsers: Any) -> None:
    """
    Register the git command parser.

    Args:
        subparsers: The subparsers object from argparse
    """
    parser = subparsers.add_parser(
        "git",
        help="Git repository management commands",
        description="Commands for managing Git repositories",
    )

    git_subparsers = parser.add_subparsers(
        title="subcommands",
        description="Available git subcommands",
        dest="subcommand",
        help="Subcommand to execute",
    )

    # Status subcommand
    status_parser = git_subparsers.add_parser(
        "status",
        help="Show repository status",
    )
    status_parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Repository path (default: current directory)",
    )

    # Branches subcommand
    branches_parser = git_subparsers.add_parser(
        "branches",
        help="List all branches",
    )
    branches_parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Repository path (default: current directory)",
    )
    branches_parser.add_argument(
        "-r", "--remote",
        action="store_true",
        help="Show remote branches",
    )

    # Clone subcommand
    clone_parser = git_subparsers.add_parser(
        "clone",
        help="Clone a repository",
    )
    clone_parser.add_argument(
        "url",
        help="Repository URL to clone",
    )
    clone_parser.add_argument(
        "destination",
        nargs="?",
        help="Destination directory (optional)",
    )
    clone_parser.add_argument(
        "--depth",
        type=int,
        help="Create a shallow clone with a history truncated to the specified number of commits",
    )


def execute(args: argparse.Namespace) -> int:
    """
    Execute the git command.

    Args:
        args: Parsed command-line arguments

    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    if not args.subcommand:
        logger.error("No subcommand specified for 'git'")
        return 1

    if args.subcommand == "status":
        return _git_status(args)
    elif args.subcommand == "branches":
        return _git_branches(args)
    elif args.subcommand == "clone":
        return _git_clone(args)
    else:
        logger.error(f"Unknown subcommand: {args.subcommand}")
        return 1


def _run_git_command(cmd: list[str], cwd: str = None) -> tuple[int, str, str]:
    """
    Run a git command.

    Args:
        cmd: Command to execute as a list
        cwd: Working directory for the command

    Returns:
        Tuple of (return_code, stdout, stderr)
    """
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False,
            cwd=cwd,
        )
        return result.returncode, result.stdout, result.stderr
    except FileNotFoundError:
        logger.error("Git is not installed or not in PATH")
        return 1, "", "Git not found"


def _git_status(args: argparse.Namespace) -> int:
    """Show git repository status."""
    repo_path = Path(args.path).resolve()

    if not repo_path.exists():
        logger.error(f"Path does not exist: {repo_path}")
        return 1

    logger.info(f"Checking status for: {repo_path}")
    returncode, stdout, stderr = _run_git_command(
        ["git", "status"],
        cwd=str(repo_path),
    )

    if returncode == 0:
        print(stdout)
        return 0
    else:
        logger.error(f"Failed to get status: {stderr}")
        return returncode


def _git_branches(args: argparse.Namespace) -> int:
    """List git branches."""
    repo_path = Path(args.path).resolve()

    if not repo_path.exists():
        logger.error(f"Path does not exist: {repo_path}")
        return 1

    cmd = ["git", "branch"]
    if args.remote:
        cmd.append("-r")
    else:
        cmd.append("-a")

    logger.info(f"Listing branches for: {repo_path}")
    returncode, stdout, stderr = _run_git_command(cmd, cwd=str(repo_path))

    if returncode == 0:
        print(stdout)
        return 0
    else:
        logger.error(f"Failed to list branches: {stderr}")
        return returncode


def _git_clone(args: argparse.Namespace) -> int:
    """Clone a git repository."""
    cmd = ["git", "clone"]

    if args.depth:
        cmd.extend(["--depth", str(args.depth)])

    cmd.append(args.url)

    if args.destination:
        cmd.append(args.destination)

    logger.info(f"Cloning repository: {args.url}")
    returncode, stdout, stderr = _run_git_command(cmd)

    if returncode == 0:
        logger.info("Repository cloned successfully")
        if stdout:
            print(stdout)
        return 0
    else:
        logger.error(f"Failed to clone repository: {stderr}")
        return returncode
