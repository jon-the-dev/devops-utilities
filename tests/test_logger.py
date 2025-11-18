"""Tests for logging functionality."""

import logging
from pathlib import Path
import pytest

from devops_utilities.core.logger import setup_logging, get_logger


class TestLogger:
    """Test the logging configuration."""

    def test_setup_logging_default(self):
        """Test default logging setup."""
        logger = setup_logging()
        assert logger is not None
        assert logger.level == logging.INFO

    def test_setup_logging_debug(self):
        """Test logging setup with DEBUG level."""
        logger = setup_logging(level="DEBUG")
        assert logger.level == logging.DEBUG

    def test_setup_logging_with_file(self, tmp_path):
        """Test logging setup with file output."""
        log_file = tmp_path / "test.log"
        logger = setup_logging(log_file=log_file)

        # Log a test message
        test_logger = get_logger("test")
        test_logger.info("Test message")

        # Verify file was created and contains message
        assert log_file.exists()
        content = log_file.read_text()
        assert "Test message" in content

    def test_get_logger(self):
        """Test getting a named logger."""
        logger = get_logger("test_module")
        assert logger is not None
        assert logger.name == "test_module"

    def test_custom_format(self):
        """Test custom log format."""
        custom_format = "%(levelname)s - %(message)s"
        logger = setup_logging(log_format=custom_format)
        assert logger is not None
