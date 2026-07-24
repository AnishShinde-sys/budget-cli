# budget-cli

A command-line tool for budget management and financial tracking. Budget CLI helps you track income, expenses, and generate financial reports directly from your terminal.

## Features

- **Budget Initialization**: Set up a new budget with default categories
- **Expense Tracking**: Record expenses with categories and descriptions
- **Income Management**: Track income from various sources
- **Budget Status**: View real-time budget summaries and health
- **Financial Reports**: Generate detailed monthly financial reports
- **Multiple Data Formats**: Export data in various formats (coming soon)
- **Data Validation**: Built-in validation for all financial entries
- **Security Checks**: Comprehensive security auditing for all operations

## Installation

### From PyPI

```bash
pip install budget-cli
```

### From Source

```bash
git clone https://github.com/AnishShinde-sys/budget-cli.git
cd budget-cli
pip install -e .
```

### Development Installation

For development or contribution:

```bash
git clone https://github.com/AnishShinde-sys/budget-cli.git
cd budget-cli
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Requirements

- Python 3.10 or higher
- pip (Python package manager)

## Usage

### Initialize a New Budget

Set up a new budget file with default categories and settings:

```bash
budget-cli init
```

This creates a budget configuration file in your home directory (`~/.budget-cli/`).

### Add Expenses

Record expenses with detailed categorization:

```bash
# Basic expense
budget-cli expense add --amount 50.00 --category "groceries"

# Expense with description
budget-cli expense add --amount 120.50 --category "utilities" --description "Monthly electricity bill"

# Multiple categories example
budget-cli expense add --amount 35.00 --category "entertainment" --description "Movie tickets"
```

### Add Income

Track income from various sources:

```bash
# Basic income entry
budget-cli income add --amount 2000.00 --source "salary"

# Income with description
budget-cli income add --amount 500.00 --source "freelance" --description "Web design project"

# Investment income
budget-cli income add --amount 150.00 --source "investments" --description "Dividend payment"
```

### View Budget Status

Check your current financial status:

```bash
budget-cli status
```

This displays:
- Total income
- Total expenses  
- Current balance
- Budget health status

### Generate Reports

Create detailed financial reports:

```bash
# Report for specific month
budget-cli report --month 2024-01

# Report for current month (default)
budget-cli report
```

## Command Reference

### Global Options

- `--help`: Show help message and exit
- `--version`: Show version and exit

### Commands

#### `init`
Initialize a new budget setup.

**Usage:** `budget-cli init`

#### `expense add`
Add a new expense entry.

**Options:**
- `--amount`: Expense amount (required)
- `--category`: Expense category (required)
- `--description`: Expense description (optional)

**Usage:** `budget-cli expense add --amount AMOUNT --category CATEGORY [--description DESCRIPTION]`

#### `income add`
Add a new income entry.

**Options:**
- `--amount`: Income amount (required)
- `--source`: Income source (required)
- `--description`: Income description (optional)

**Usage:** `budget-cli income add --amount AMOUNT --source SOURCE [--description DESCRIPTION]`

#### `status`
View current budget status and summary.

**Usage:** `budget-cli status`

#### `report`
Generate financial reports.

**Options:**
- `--month`: Month for report in YYYY-MM format (optional)

**Usage:** `budget-cli report [--month MONTH]`

## Development

### Project Structure

```
budget-cli/
├── budget_cli/          # Main package directory
│   ├── __init__.py      # Package initialization
│   └── cli.py           # CLI implementation
├── tests/               # Test suite
│   ├── __init__.py
│   └── test_cli.py      # CLI tests
├── .github/             # GitHub configuration
│   ├── workflows/       # CI/CD workflows
│   └── dependabot.yml   # Dependency updates
└── pyproject.toml       # Project configuration
```

### Running Tests

The project uses pytest for testing with coverage reporting:

```bash
# Run all tests with coverage
pytest --cov=budget_cli --cov-report=term

# Run tests with detailed coverage report
pytest --cov=budget_cli --cov-report=term-missing

# Run specific test file
pytest tests/test_cli.py
```

### Code Quality Tools

The project maintains high code quality standards using several tools:

- **Black**: Code formatting (line length: 100)
- **Flake8**: Linting with complexity checks
- **Bandit**: Security vulnerability scanning
- **Pytest**: Testing framework with coverage

```bash
# Format code
black .

# Check formatting without changes
black --check --diff .

# Run linter
flake8 budget_cli tests

# Run security checks
bandit -r budget_cli
```

### Building and Publishing

For building and publishing to PyPI:

```bash
# Build the package
python -m build

# Check package metadata
twine check dist/*

# Publish to PyPI (requires credentials)
twine upload dist/*
```

## CI/CD

This project uses GitHub Actions for continuous integration and deployment:

### CI Pipeline

- **Triggers**: Every push to main/develop branches and pull requests
- **Python Versions**: Tests against Python 3.10, 3.11, and 3.12
- **Quality Checks**: 
  - Linting with Flake8
  - Formatting check with Black
  - Security scanning with Bandit
- **Testing**: Comprehensive test suite with coverage
- **Coverage Reports**: Automatic upload to Codecov

### Release Pipeline

- **Triggers**: Version tags (e.g., `v1.0.0`)
- **Steps**:
  - Build package distributions
  - Publish to PyPI automatically
  - Create GitHub Release with release notes

## Contributing

We welcome contributions! Here's how to get started:

1. **Fork the repository**
   ```bash
   # Click the "Fork" button on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/budget-cli.git
   cd budget-cli
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

4. **Make your changes**
   - Write code following the project's style guidelines
   - Add tests for new functionality
   - Ensure all tests pass

5. **Run quality checks**
   ```bash
   black .
   flake8 budget_cli tests
   pytest --cov=budget_cli
   ```

6. **Commit your changes**
   ```bash
   git commit -m 'Add some amazing feature'
   ```

7. **Push to your branch**
   ```bash
   git push origin feature/amazing-feature
   ```

8. **Open a Pull Request**
   - Provide a clear description of your changes
   - Reference any related issues
   - Ensure CI checks pass

## Versioning

This project follows [Semantic Versioning](https://semver.org/):
- **MAJOR**: Incompatible API changes
- **MINOR**: Backward-compatible functionality additions
- **PATCH**: Backward-compatible bug fixes

Current version: **0.1.0** (Alpha)

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

- **Issues**: Report bugs and request features on [GitHub Issues](https://github.com/AnishShinde-sys/budget-cli/issues)
- **Discussions**: Ask questions and share ideas on [GitHub Discussions](https://github.com/AnishShinde-sys/budget-cli/discussions)
- **Email**: anishshinde@example.com

## Roadmap

### Upcoming Features

- [ ] Data export (CSV, JSON, Excel)
- [ ] Budget category management
- [ ] Recurring transactions
- [ ] Budget goals and alerts
- [ ] Multi-currency support
- [ ] Cloud synchronization
- [ ] Advanced reporting and analytics
- [ ] Budget templates
- [ ] Import from other budgeting tools

## Acknowledgments

- Built with [Click](https://click.palletsprojects.com/) for CLI functionality
- Uses [PyYAML](https://pyyaml.org/) for configuration management
- Table formatting powered by [Tabulate](https://github.com/astanin/python-tabulate)
- Testing with [Pytest](https://pytest.org/)

---

**Made with ❤️ for personal finance management**
