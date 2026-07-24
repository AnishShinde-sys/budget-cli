"""Tests for the CLI module."""

import pytest
from click.testing import CliRunner

from budget_cli.cli import cli


@pytest.fixture
def runner():
    """Create a CLI runner for testing."""
    return CliRunner()


def test_cli_help(runner):
    """Test the CLI help command."""
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0
    assert "Budget CLI" in result.output


def test_init_command(runner):
    """Test the init command."""
    result = runner.invoke(cli, ["init"])
    assert result.exit_code == 0
    assert "Initializing budget" in result.output


def test_expense_command(runner):
    """Test the expense command."""
    result = runner.invoke(
        cli,
        [
            "expense",
            "--amount",
            "50.00",
            "--category",
            "groceries",
            "--description",
            "Weekly groceries",
        ],
    )
    assert result.exit_code == 0
    assert "Added expense" in result.output
    assert "$50.00" in result.output


def test_income_command(runner):
    """Test the income command."""
    result = runner.invoke(
        cli,
        ["income", "--amount", "2000.00", "--source", "salary", "--description", "Monthly salary"],
    )
    assert result.exit_code == 0
    assert "Added income" in result.output
    assert "$2000.00" in result.output


def test_status_command(runner):
    """Test the status command."""
    result = runner.invoke(cli, ["status"])
    assert result.exit_code == 0
    assert "Budget status" in result.output


def test_report_command(runner):
    """Test the report command."""
    result = runner.invoke(cli, ["report", "--month", "2024-01"])
    assert result.exit_code == 0
    assert "Generating report" in result.output
