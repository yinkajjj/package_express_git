# Package Express Shipping Quote Calculator

A simple console-based application for calculating shipping quotes based on package weight and dimensions.

## Requirements

- The program prompts for package weight.
- If the weight is greater than 50, it displays an error and ends.
- The program prompts for package width, height, and length.
- If the total dimensions (width + height + length) exceed 50, it displays an error and ends.
- The shipping quote is calculated as: `(width * height * length * weight) / 100`.
- The final quote is displayed as a dollar amount.

## How to Run

1. Ensure you have Python installed on your system.
2. Run the application using the following command:
   ```bash
   python main.py
   ```

## Example Usage

```text
Welcome to Package Express. Please follow the instructions below.
Please enter the package weight:
40
Please enter the package width:
10
Please enter the package height:
12
Please enter the package length:
11
Your estimated total for shipping this package is: $528.00
Thank you!
```
