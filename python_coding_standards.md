# Python Coding Standards

## Overview

This document defines the coding standards for our Python open source project. These guidelines ensure code consistency, readability, and maintainability across all contributors.

## Code Style

### PEP 8 Compliance

All code must follow [PEP 8](https://peps.python.org/pep-0008/) style guidelines with the following specifications:

- **Line length**: Maximum 88 characters (Black formatter default)
- **Indentation**: 4 spaces (no tabs)
- **Imports**: Organized in three groups (standard library, third-party, local) with blank lines between groups

### Formatting Tool

Use **Black** as the automatic code formatter:

```bash
black .
```

Configuration in `pyproject.toml`:
```toml
[tool.black]
line-length = 88
target-version = ['py38', 'py39', 'py310', 'py311']
```

## Naming Conventions

- **Variables and functions**: `snake_case`
  ```python
  user_count = 0
  def calculate_total_price():
  ```

- **Classes**: `PascalCase`
  ```python
  class UserAccount:
  ```

- **Constants**: `UPPER_SNAKE_CASE`
  ```python
  MAX_RETRY_ATTEMPTS = 3
  API_TIMEOUT = 30
  ```

- **Private members**: Prefix with single underscore
  ```python
  def _internal_helper():
      pass
  ```

- **Protected members**: Prefix with single underscore
  ```python
  self._protected_attribute = value
  ```

## Documentation

### Docstrings

Use **Google-style docstrings** for all public modules, classes, and functions:

```python
def fetch_user_data(user_id: int, include_deleted: bool = False) -> dict:
    """Fetch user data from the database.

    Args:
        user_id: The unique identifier for the user.
        include_deleted: Whether to include deleted users in the search.

    Returns:
        A dictionary containing user information with keys: id, name, email.

    Raises:
        UserNotFoundError: If the user doesn't exist.
        DatabaseConnectionError: If unable to connect to the database.

    Example:
        >>> user = fetch_user_data(123)
        >>> print(user['name'])
        'John Doe'
    """
```

### Comments

- Use comments sparingly; prefer self-documenting code
- Write comments for complex logic or non-obvious decisions
- Keep comments up-to-date with code changes

```python
# Good: Explains WHY
# Use exponential backoff to avoid overwhelming the API during rate limiting
retry_delay = 2 ** attempt

# Bad: Explains WHAT (code already does this)
# Increment counter by 1
counter += 1
```

## Type Hints

Use type hints for all function signatures and class attributes:

```python
from typing import List, Optional, Dict, Union

def process_items(
    items: List[str],
    max_count: Optional[int] = None,
    metadata: Dict[str, Union[str, int]] = None
) -> List[str]:
    """Process a list of items."""
    if metadata is None:
        metadata = {}
    # Implementation
    return processed_items
```

Use `mypy` for static type checking:
```bash
mypy --strict .
```

## Error Handling

### Exception Usage

- Use specific exception types rather than generic `Exception`
- Create custom exceptions for domain-specific errors
- Always provide meaningful error messages

```python
class InvalidConfigurationError(Exception):
    """Raised when configuration is invalid or incomplete."""
    pass

def load_config(path: str) -> dict:
    """Load configuration from file."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Configuration file not found: {path}")
    
    try:
        with open(path) as f:
            config = json.load(f)
    except json.JSONDecodeError as e:
        raise InvalidConfigurationError(f"Invalid JSON in {path}: {e}")
    
    return config
```

### Context Managers

Always use context managers for resource handling:

```python
# Good
with open('file.txt', 'r') as f:
    data = f.read()

# Bad
f = open('file.txt', 'r')
data = f.read()
f.close()
```

## Code Organization

### Module Structure

Organize modules in the following order:

1. Module docstring
2. Imports (standard library, third-party, local)
3. Constants
4. Exception classes
5. Public classes and functions
6. Private classes and functions
7. Main execution block (if applicable)

```python
"""Module for user authentication and authorization."""

import os
import logging
from typing import Optional

from flask import request
import jwt

from .models import User
from .exceptions import AuthenticationError

# Constants
TOKEN_EXPIRY_HOURS = 24
SECRET_KEY = os.getenv('SECRET_KEY')

# Exception classes
class InvalidTokenError(AuthenticationError):
    """Raised when token is invalid or expired."""
    pass

# Public functions
def authenticate_user(username: str, password: str) -> Optional[User]:
    """Authenticate a user with credentials."""
    pass

# Private functions
def _hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    pass
```

### File and Directory Structure

```
project/
├── src/
│   └── project_name/
│       ├── __init__.py
│       ├── core/
│       ├── utils/
│       └── models/
├── tests/
│   ├── unit/
│   └── integration/
├── docs/
├── pyproject.toml
├── README.md
└── LICENSE
```

## Testing

### Test Requirements

- Minimum 80% code coverage
- Use `pytest` as the testing framework
- Follow the Arrange-Act-Assert pattern

```python
def test_calculate_discount():
    # Arrange
    original_price = 100.0
    discount_percent = 20
    
    # Act
    final_price = calculate_discount(original_price, discount_percent)
    
    # Assert
    assert final_price == 80.0
```

### Test Naming

- Test functions: `test_<function_name>_<scenario>`
- Test classes: `Test<ClassName>`

```python
class TestUserAccount:
    def test_create_user_with_valid_email(self):
        pass
    
    def test_create_user_with_invalid_email_raises_error(self):
        pass
```

### Fixtures and Mocking

Use pytest fixtures for test setup:

```python
import pytest

@pytest.fixture
def sample_user():
    """Provide a sample user for testing."""
    return User(id=1, name="Test User", email="test@example.com")

def test_user_email_update(sample_user):
    sample_user.update_email("newemail@example.com")
    assert sample_user.email == "newemail@example.com"
```

## Code Quality Tools

### Required Tools

Configure these tools in your development environment:

1. **Black**: Code formatting
2. **isort**: Import sorting
3. **flake8**: Linting
4. **mypy**: Type checking
5. **pylint**: Additional linting
6. **pytest**: Testing
7. **coverage**: Code coverage

### Pre-commit Hooks

Use pre-commit hooks to enforce standards:

`.pre-commit-config.yaml`:
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.3.0
    hooks:
      - id: mypy
```

## Best Practices

### Python Version

- **Minimum supported version**: Python 3.8
- **Recommended version**: Python 3.11+
- Use features compatible with the minimum version

### Dependencies

- Pin dependency versions in `requirements.txt`
- Use `pyproject.toml` for project metadata
- Minimize dependencies; avoid unnecessary packages

```toml
[project]
name = "my-project"
version = "1.0.0"
requires-python = ">=3.8"
dependencies = [
    "requests>=2.28.0,<3.0.0",
    "pydantic>=2.0.0,<3.0.0",
]
```

### Security

- Never commit secrets, API keys, or passwords
- Use environment variables for sensitive configuration
- Validate all user inputs
- Use parameterized queries for database operations

```python
# Good
user_id = sanitize_input(request.args.get('user_id'))
query = "SELECT * FROM users WHERE id = ?"
cursor.execute(query, (user_id,))

# Bad - SQL injection vulnerability
user_id = request.args.get('user_id')
query = f"SELECT * FROM users WHERE id = {user_id}"
cursor.execute(query)
```

### Performance

- Use list comprehensions over loops when appropriate
- Prefer generators for large datasets
- Use `__slots__` for classes with many instances
- Profile before optimizing

```python
# Good: Generator for memory efficiency
def read_large_file(file_path: str):
    with open(file_path) as f:
        for line in f:
            yield line.strip()

# Good: List comprehension
squares = [x**2 for x in range(10)]

# Good: Use __slots__ for data classes
class Point:
    __slots__ = ['x', 'y']
    
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
```

## Git Workflow

### Commit Messages

Follow conventional commit format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

Example:
```
feat(auth): add OAuth2 authentication

Implement OAuth2 flow for third-party authentication providers.
Supports Google and GitHub initially.

Closes #123
```

### Branch Naming

- Feature branches: `feature/<description>`
- Bug fixes: `fix/<issue-number>-<description>`
- Documentation: `docs/<description>`

### Pull Requests

- Include tests for new features
- Update documentation
- Pass all CI checks
- Request review from at least one maintainer

## Code Review Guidelines

### For Authors

- Keep PRs focused and reasonably sized
- Write clear PR descriptions
- Respond to feedback constructively
- Update PR based on review comments

### For Reviewers

- Review within 48 hours when possible
- Be constructive and specific
- Approve when code meets standards
- Suggest improvements, don't demand perfection

## Accessibility and Inclusivity

- Use inclusive language in code and documentation
- Avoid culturally specific idioms in comments
- Provide clear examples for non-native English speakers
- Consider internationalization (i18n) needs

## Resources

- [PEP 8 Style Guide](https://peps.python.org/pep-0008/)
- [PEP 257 Docstring Conventions](https://peps.python.org/pep-0257/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Real Python Best Practices](https://realpython.com/tutorials/best-practices/)

## Enforcement

These standards are enforced through:

1. Automated CI/CD checks
2. Pre-commit hooks
3. Code review process
4. Regular code quality audits

## Updates

This document is a living standard. Propose changes via pull request with rationale and team discussion.

---

**Last Updated**: February 2026  
**Version**: 1.0
