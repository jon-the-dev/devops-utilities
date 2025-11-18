# DevOps Utilities

A modern Python CLI application providing a collection of utilities for DevOps tasks.

## Features

- **Structured Commands**: Organized command hierarchy with subcommands
- **Logging**: Built-in logging configuration with customizable levels
- **Modern Packaging**: Uses pyproject.toml and follows PEP 517/518
- **Type Hints**: Full type annotations for better IDE support
- **Testing**: Comprehensive test suite with pytest
- **Code Quality**: Pre-configured with black, ruff, and mypy
- **Developer Tools**: Pre-commit hooks and Makefile for common tasks

## Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/devops-utilities.git
cd devops-utilities

# Install in development mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

### Using Make

```bash
# Install with development dependencies
make install-dev

# Install pre-commit hooks
make pre-commit
```

## Usage

The application provides a CLI interface with multiple commands and subcommands.

### General Syntax

```bash
devops-utils [OPTIONS] COMMAND [SUBCOMMAND] [ARGS]

# Or use the shorter alias
du [OPTIONS] COMMAND [SUBCOMMAND] [ARGS]

# Or run as a module
python -m devops_utilities [OPTIONS] COMMAND [SUBCOMMAND] [ARGS]
```

### Global Options

- `--version`: Show version information
- `--log-level {DEBUG,INFO,WARNING,ERROR,CRITICAL}`: Set logging level (default: INFO)
- `--log-file PATH`: Write logs to a file
- `--help`: Show help message

### Commands

#### System Commands

Manage and query system information.

```bash
# Display system information
devops-utils system info

# Display detailed system information
devops-utils system info --detailed

# Check if a tool is available
devops-utils system check docker
devops-utils system check python3

# Display disk usage
devops-utils system disk
devops-utils system disk /home
```

#### Docker Commands

Manage Docker containers and images.

```bash
# List running containers
devops-utils docker list

# List all containers (including stopped)
devops-utils docker list --all

# Clean up Docker resources
devops-utils docker cleanup --containers
devops-utils docker cleanup --images
devops-utils docker cleanup --all

# Display container statistics
devops-utils docker stats
devops-utils docker stats my-container
```

#### Git Commands

Manage Git repositories.

```bash
# Show repository status
devops-utils git status
devops-utils git status /path/to/repo

# List branches
devops-utils git branches
devops-utils git branches --remote

# Clone a repository
devops-utils git clone https://github.com/user/repo.git
devops-utils git clone https://github.com/user/repo.git /path/to/destination
devops-utils git clone https://github.com/user/repo.git --depth 1
```

### Examples

```bash
# Get system info with debug logging
devops-utils --log-level DEBUG system info

# Check multiple tools
devops-utils system check docker
devops-utils system check kubectl
devops-utils system check helm

# Clean Docker with logging to file
devops-utils --log-file cleanup.log docker cleanup --all

# Clone a shallow repository
devops-utils git clone https://github.com/user/repo.git --depth 1
```

## Development

### Project Structure

```
devops-utilities/
├── src/
│   └── devops_utilities/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py              # Main CLI entry point
│       ├── core/
│       │   ├── __init__.py
│       │   └── logger.py       # Logging configuration
│       └── commands/
│           ├── __init__.py
│           ├── system_command.py
│           ├── docker_command.py
│           └── git_command.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_cli.py
│   ├── test_logger.py
│   └── test_system_command.py
├── docs/                        # Documentation
├── pyproject.toml              # Project metadata and dependencies
├── Makefile                    # Development tasks
├── .pre-commit-config.yaml     # Pre-commit hooks
└── .editorconfig               # Editor configuration
```

### Adding New Commands

1. Create a new command module in `src/devops_utilities/commands/`:

```python
"""My new command."""

import argparse
from typing import Any
from devops_utilities.core.logger import get_logger

logger = get_logger(__name__)


def register_parser(subparsers: Any) -> None:
    """Register the command parser."""
    parser = subparsers.add_parser(
        "mycommand",
        help="My command description",
    )

    # Add subcommands
    cmd_subparsers = parser.add_subparsers(
        dest="subcommand",
        help="Subcommand to execute",
    )

    # Add subcommand
    subcmd_parser = cmd_subparsers.add_parser(
        "action",
        help="Perform an action",
    )
    subcmd_parser.add_argument("arg", help="Argument")


def execute(args: argparse.Namespace) -> int:
    """Execute the command."""
    logger.info(f"Executing mycommand with {args}")
    # Implementation here
    return 0
```

2. Register the command in `src/devops_utilities/cli.py`:

```python
from devops_utilities.commands import mycommand

# In create_parser():
mycommand.register_parser(subparsers)

# In main():
elif args.command == "mycommand":
    return mycommand.execute(args)
```

3. Add tests in `tests/test_mycommand.py`

### Running Tests

```bash
# Run all tests
make test

# Or use pytest directly
pytest

# Run with coverage
pytest --cov=devops_utilities --cov-report=html

# Run specific test file
pytest tests/test_cli.py

# Run specific test
pytest tests/test_cli.py::TestCLI::test_create_parser
```

### Code Quality

```bash
# Format code with black
make format

# Run linting
make lint

# Type checking
make type-check

# Run all quality checks
make format lint type-check
```

### Development Workflow

```bash
# Install development dependencies
make install-dev

# Install pre-commit hooks
make pre-commit

# Make changes to code

# Run tests
make test

# Format and lint
make format lint

# Create commit (pre-commit hooks will run automatically)
git commit -m "Your changes"
```

## Architecture

### Design Principles

1. **Modularity**: Each command is a separate module with clear responsibilities
2. **Extensibility**: Easy to add new commands and subcommands
3. **Logging**: Comprehensive logging throughout the application
4. **Error Handling**: Proper exception handling and user-friendly error messages
5. **Type Safety**: Full type annotations for better IDE support and fewer bugs
6. **Testing**: Comprehensive test coverage for reliability

### Command Pattern

Each command follows a consistent pattern:

```python
def register_parser(subparsers):
    """Register argparse subparser for this command."""
    pass

def execute(args):
    """Execute the command with parsed arguments."""
    pass
```

This pattern makes it easy to add new commands without modifying the core CLI logic.

## Requirements

- Python 3.8+
- pip

## License

MIT License - see LICENSE file for details

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and quality checks (`make test lint`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Roadmap

- [ ] Add more commands (kubernetes, aws, terraform)
- [ ] Configuration file support
- [ ] Interactive mode
- [ ] Shell completion
- [ ] Better error messages
- [ ] More comprehensive documentation

## Support

For issues, questions, or contributions, please open an issue on GitHub.
