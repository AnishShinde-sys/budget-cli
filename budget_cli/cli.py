"""Main CLI entry point for budget-cli."""

import click


@click.group()
@click.version_option(version=__import__("budget_cli").__version__)
def cli():
    """Budget CLI - A command-line tool for budget management."""
    pass


@cli.command()
def init():
    """Initialize a new budget."""
    click.echo("Initializing budget...")


@cli.command()
@click.option("--amount", type=float, required=True, help="Expense amount")
@click.option("--category", required=True, help="Expense category")
@click.option("--description", default="", help="Expense description")
def expense(amount, category, description):
    """Add an expense."""
    click.echo(f"Added expense: ${amount:.2f} for {category} - {description}")


@cli.command()
@click.option("--amount", type=float, required=True, help="Income amount")
@click.option("--source", required=True, help="Income source")
@click.option("--description", default="", help="Income description")
def income(amount, source, description):
    """Add income."""
    click.echo(f"Added income: ${amount:.2f} from {source} - {description}")


@cli.command()
def status():
    """View current budget status."""
    click.echo("Budget status: OK")


@cli.command()
@click.option("--month", help="Month for report (YYYY-MM)")
def report(month):
    """Generate a report."""
    click.echo(f"Generating report for {month or 'current month'}...")


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
