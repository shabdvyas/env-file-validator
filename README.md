# Env File Validator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Check .env files for duplicate keys, empty values, bad keys and unquoted values.

## Features

- Detects duplicate keys and missing '=' signs
- Flags empty values and unquoted values with spaces
- Strict mode also flags lowercase keys
- Exit code 1 when errors are found (CI-friendly)

## How to Run

```bash
python3 env_file_validator.py
```

Or with arguments:

```bash
python3 env_file_validator.py .env
```

No extra packages needed - Python standard library only.

## Example Output

```
Checking .env: 4 key(s) found
  Line 5: [ERROR] Duplicate key 'DATABASE_URL' (first defined on line 2)
Summary: 1 error(s), 1 warning(s)
```

## Author

**Shabd Vyas** - Junior AI Engineer
