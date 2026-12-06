
# Interactive Calculator & Unit Converter

# Function to get a valid number
def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Invalid input! Please enter a number.")


# Basic Calculator
def calculator():
    print("\n--- Basic Calculator ---")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Enter your choice (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        else:
            print("Invalid choice! Enter between 1 and 4.")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print("Error! Cannot divide by zero.")
        else:
            print("Result:", num1 / num2)


# Kilometres to Miles
def km_to_miles():
    print("\n--- Kilometres to Miles ---")

    km = get_number("Enter distance in kilometres: ")

    miles = km * 0.621371

    print("Distance in miles:", round(miles, 2))


# Celsius to Fahrenheit
def celsius_to_fahrenheit():
    print("\n--- Celsius to Fahrenheit ---")

    celsius = get_number("Enter temperature in Celsius: ")

    fahrenheit = (celsius * 9/5) + 32

    print("Temperature in Fahrenheit:", round(fahrenheit, 2))


# Currency Converter (INR to USD)
def currency_converter():
    print("\n--- Currency Converter ---")
    print("Converts Indian Rupees (INR) to US Dollars (USD)")

    inr = get_number("Enter amount in INR: ")

    # Example exchange rate (update when required)
    exchange_rate = 0.012

    usd = inr * exchange_rate

    print("Amount in USD:", round(usd, 2))
    print("Note: This uses an example exchange rate.")


# Main Menu
def main():

    while True:

        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Basic Calculator")
        print("2. Kilometres to Miles")
        print("3. Celsius to Fahrenheit")
        print("4. Currency Converter (INR to USD)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            km_to_miles()

        elif choice == "3":
            celsius_to_fahrenheit()

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


# Run the program
main()
