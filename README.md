# Tip Calculator

A small command-line application that calculates a tip from a bill amount and tip percentage, then displays the tip and total. It is implemented in Python using only the standard library.

## Features

- Calculate a tip amount from a bill and percentage.
- Display the tip and bill total to two decimal places.
- Reject negative bill amounts and negative tip percentages.
- Include unit tests for calculation and validation behavior.

## Tech Stack

- Python 3
- Python standard library (`unittest` for tests)

## Prerequisites

- Python 3 installed and available as `python` (or use `python3` on systems where that is the command).
- No third-party packages are required.

## Setup

Clone the repository and enter its directory:

```bash
git clone https://github.com/carolinamateos-crypto/test-app.git
cd test-app
```

No dependency installation is needed.

## Usage

Run the calculator from the project root:

```bash
python main.py
```

Enter the bill amount and tip percentage when prompted. For example, for a bill of `80` and a tip of `15`, the application prints the tip (`12.00`) and total (`92.00`).

## Tests

Run the test suite from the project root:

```bash
python -m unittest discover -s tests
```

The tests cover a standard tip calculation, a zero-percent tip, and validation of negative inputs.

## Project Structure

```text
.
├── main.py             # Tip calculation function and interactive CLI
├── tests/
│   └── test_main.py    # Unit tests
└── .gitignore          # Python cache and virtual environment exclusions
```
