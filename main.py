"""A tiny command-line tip calculator."""


def calculate_tip(bill: float, tip_percent: float) -> float:
    """Return the tip amount for a bill and percentage."""
    if bill < 0:
        raise ValueError("The bill cannot be negative.")
    if tip_percent < 0:
        raise ValueError("The tip percentage cannot be negative.")
    return bill * tip_percent / 100


def main() -> None:
    """Prompt for bill and tip percentage, then print the total."""
    try:
        bill = float(input("Bill amount: "))
        tip_percent = float(input("Tip percentage: "))
        tip = calculate_tip(bill, tip_percent)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"Tip: {tip:.2f}")
    print(f"Total: {bill + tip:.2f}")


if __name__ == "__main__":
    main()
