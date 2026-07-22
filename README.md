# Password Generator Pro

A feature-rich password generator built with Python. It supports random passwords, memorable passphrases, pronounceable passwords, pattern-based generation, and strength evaluation — via an interactive terminal menu or CLI.

## Features

- **Random passwords** — control length, character sets, and minimum counts
- **Passphrases** — combine dictionary words with custom separators
- **Pronounceable passwords** — alternating vowels and consonants
- **Pattern-based generation** — templates like `LLLUUUDDDSSS`
- **Strength evaluation** — entropy-based feedback
- **Interactive menu** — powered by [questionary](https://github.com/tmbo/questionary)
- **CLI mode** — scriptable subcommands for automation
- **Clipboard & file export** — optional copy/save helpers

## Requirements

- Python 3.8+
- `questionary` (required for the interactive menu)
- `pyperclip` (optional, for clipboard support)

## Installation

```bash
git clone https://github.com/ahmadreza-log/password-generator.git
cd password-generator
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

## Usage

### Interactive menu

```bash
python main.py
```

### CLI examples

```bash
# Random password (16 chars by default)
python main.py random

# Longer password with symbols
python main.py random -l 24 --symbols

# Generate 5 passwords and save them
python main.py random -c 5 --save passwords.txt

# Passphrase
python main.py passphrase -n 5 --capitalize --number

# Pronounceable password
python main.py pronounce -l 12

# Pattern-based password
python main.py pattern LLLUUUDDDSSS

# Evaluate strength
python main.py strength "MyP@ssw0rd!"
```

### Pattern legend

| Token | Meaning   |
|-------|-----------|
| `l` / `L` | Lowercase |
| `u` / `U` | Uppercase |
| `d` / `D` | Digit     |
| `s` / `S` | Symbol    |

Any other character in the pattern is kept as-is.

## Project structure

```
password-generator/
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## Security notes

- Passwords are generated with Python’s `secrets` module (cryptographically strong).
- Do not commit generated password files (e.g. `passwords.txt`) to version control.
- Prefer longer passphrases or high-entropy random passwords for important accounts.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
