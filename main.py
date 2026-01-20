# Welcome to Package Express. Please follow the instructions below.
# This program calculates a shipping quote based on package weight and dimensions.

def main():
    # 1. The first line of the program must be: "Welcome to Package Express. Please follow the instructions below."
    print("Welcome to Package Express. Please follow the instructions below.")

    # 2. The user must then be prompted for the package weight.
    try:
        weight = float(input("Please enter the package weight:\n"))
    except ValueError:
        print("Invalid input. Please enter a numeric value for weight.")
        return

    # 3. If the weight is greater than 50, display the error message, 
    # "Package too heavy to be shipped via Package Express. Have a good day." 
    # At this point the program would end.
    if weight > 50:
        print("Package too heavy to be shipped via Package Express. Have a good day.")
        return

    # 4. The user must then be prompted for the package width.
    try:
        width = float(input("Please enter the package width:\n"))
        
        # 5. Then the package height.
        height = float(input("Please enter the package height:\n"))
        
        # 6. Then the package length.
        length = float(input("Please enter the package length:\n"))
    except ValueError:
        print("Invalid input. Please enter numeric values for dimensions.")
        return

    # 7. If the dimensions total greater than 50, display the error message, 
    # "Package too big to be shipped via Package Express." 
    # At this point the program would end.
    if (width + height + length) > 50:
        print("Package too big to be shipped via Package Express.")
        return

    # 8. Next, multiply the three dimensions (height, width, & length) together, 
    # and multiply the product by the weight. Finally, divide the outcome by 100.
    # 9. The result of that calculation is the quote.
    quote = (width * height * length * weight) / 100

    # 10. Display the quote to the user as a dollar amount.
    print(f"Your estimated total for shipping this package is: ${quote:.2f}")
    print("Thank you!")

# 11. Add comments to each line or block of your code to explain what it does exactly.
if __name__ == "__main__":
    main()
