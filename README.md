# budget-cli

A command-line tool for budget management and financial tracking.

## Features

- Track income and expenses
- Generate financial reports
- Manage budgets across multiple categories
- Data export in multiple formats
- Built-in data validation and security checks

## Installation

### From PyPI

```bash
pip install budget-cli
```

### From source

```bash
git clone https://github.com/AnishShinde-sys/budget-cli.git
cd budget-cli
pip install -e .
```

## Development Installation

```bash
git clone https://github.com/AnishShinde-sys/budget-cli.git
cd budget-cli
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## Usage

```bash
# Initialize a new budget
budget-cli init

# Add an expense
budget-cli expense add --amount 50.00 --category "groceries" --description "Weekly groceries"

# Add income
budget-cli income add --amount 2000.00 --source "salary" --description "Monthly salary"

# View current budget status
budget-cli status

# Generate a report
budget-cli report --month 2024-01
```

## Development

### Running Tests

```bash
pytest --cov=budget_cli --cov-report=term
```

### Code Quality

The project uses several tools to maintain code quality:

- **Black**: Code formatting
- **Flake8**: Linting
- **Bandit**: Security checks
- **Pytest**: Testing framework with coverage

```bash
# Format code
black .

# Check formatting
black --check --diff .

# Run linter
flake8 .

# Run security checks
bandit -r .
```

### CI/CD

This project uses GitHub Actions for continuous integration:

- **CI Pipeline**: Runs on every push to main/develop branches and on pull requests
- **Testing**: Tests against Python 3.10, 3.11, and 3.12
- **Code Quality**: Includes linting, formatting, and security checks
- **Coverage**: Uploads coverage reports to Codecov
- **Release**: Automated PyPI publishing on version tags

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please ensure all tests pass and code follows the project's style guidelines.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues, questions, or contributions, please visit the [GitHub repository](https://github.com/AnishShinde-sys/budget-cli).
