# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.0] - 2026-07-24

### Added
- Initial release of budget-cli command-line tool
- Budget initialization with default setup
- Expense tracking with categories and descriptions
- Income management with source tracking
- Budget status overview and financial health monitoring
- Financial report generation with monthly summaries
- Comprehensive command-line interface with Click framework
- Support for multiple expense categories and income sources
- Data validation for all financial entries
- Detailed usage documentation and examples

### Features
- **Budget Commands**: `init`, `expense add`, `income add`, `status`, `report`
- **Flexible Input**: Command-line options for amount, category, source, and descriptions
- **Real-time Status**: View current balance, total income, and expenses
- **Monthly Reports**: Generate financial reports for specific months
- **Cross-platform**: Works on macOS, Linux, and Windows
- **Modern Python**: Supports Python 3.10, 3.11, and 3.12

### Documentation
- Comprehensive README with installation and usage instructions
- Command reference documentation
- Development setup and contribution guidelines
- CI/CD pipeline documentation
- Testing and code quality guidelines

### Infrastructure
- GitHub Actions CI/CD pipeline
- Multi-platform testing (Linux, macOS, Windows)
- Automated testing with pytest
- Code quality checks (Black, Flake8, Bandit)
- Test coverage reporting
- Automated release workflow

### Technical
- Package configuration with pyproject.toml
- Dependency management with requirements.txt
- Development dependencies for testing and quality tools
- Entry point configuration for CLI command
- Proper package structure and module organization

## [Unreleased]

### Planned
- Data export functionality (CSV, JSON, Excel)
- Budget category management
- Recurring transactions
- Budget goals and alerts
- Multi-currency support
- Cloud synchronization
- Advanced reporting and analytics
- Budget templates
- Import from other budgeting tools
