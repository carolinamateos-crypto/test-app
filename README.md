# Tip Calculator

A small command-line application that calculates a tip from a bill amount and tip percentage, then displays the tip and total.

## Project Overview

The project is a single-file Python CLI. It prompts for a bill amount and tip percentage, validates that neither is negative, and prints the calculated tip and total to two decimal places. Invalid numeric input and negative values are reported as errors.

## Features

- Calculates tip amounts from a bill and percentage.
- Displays the tip and final total with two decimal places.
- Rejects negative bill amounts and tip percentages.
- Handles invalid numeric input with an error message.

## Tech Stack

- Python
- Python standard library only; no external packages are used.

## Prerequisites

- Python 3.6 or later (the code uses formatted string literals).

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/carolinamateos-crypto/test-app.git
   cd test-app
   ```
2. No dependency installation is required.

## Usage

Run the program from the repository root:

```bash
python main.py
```

Enter the bill amount and tip percentage when prompted. For example, entering `50` and `15` prints a tip of `7.50` and a total of `57.50`.

## Testing

No test suite or test command is present in the repository.

## Project Structure

```text
.
└── main.py    # CLI entry point and tip calculation function
```
