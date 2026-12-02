print("===== INTERACTIVE CALCULATOR & CONVERTER =====")
print("\n1. Arithmetic Calculator")
print("2. Unit Converter")
print("3. Currency Converter")
print("4. Square and Square Root")
print("5. Percentage Calculator")
print("6. Discount Calculator")
main_choice = input("\nEnter your choice (1-6): ")
if main_choice == "1":
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    choice = input("Select operation: ")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero!")
    else:
        print("Invalid choice!")
elif main_choice == "2":
    print("\n1. Kilometers to Miles")
    print("2. Kilograms to Pounds")
    print("3. Celsius to Fahrenheit")
    choice = input("Select conversion: ")
    if choice == "1":
        km = float(input("Enter kilometers: "))
        print("Miles:", km * 0.621371)
    elif choice == "2":
        kg = float(input("Enter kilograms: "))
        print("Pounds:", kg * 2.20462)
    elif choice == "3":
        celsius = float(input("Enter Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print("Fahrenheit:", fahrenheit)
    else:
        print("Invalid choice!")
elif main_choice == "3":
    print("\n1. INR to USD")
    print("2. USD to INR")
    choice = input("Select conversion: ")
    rate = 0.012  # Example fixed rate, not live exchange rate
    if choice == "1":
        inr = float(input("Enter INR amount: "))
        print("USD:", round(inr * rate, 2))
    elif choice == "2":
        usd = float(input("Enter USD amount: "))
        print("INR:", round(usd / rate, 2))
    else:
        print("Invalid choice!")
elif main_choice == "4":
    print("\n1. Square")
    print("2. Square Root")
    choice = input("Select operation: ")
    num = float(input("Enter a number: "))
    if choice == "1":
        print("Square:", num ** 2)
    elif choice == "2":
        if num >= 0:
            print("Square Root:", num ** 0.5)
        else:
            print("Cannot calculate square root of a negative number!")
    else:
        print("Invalid choice!")
elif main_choice == "5":
    total = float(input("Enter total marks: "))
    obtained = float(input("Enter obtained marks: "))
    if total > 0 and 0 <= obtained <= total:
        percentage = (obtained / total) * 100
        print("Percentage:", round(percentage, 2), "%")
    else:
        print("Please enter valid marks!")
elif main_choice == "6":
    price = float(input("Enter original price: "))
    discount = float(input("Enter discount percentage: "))
    if price >= 0 and 0 <= discount <= 100:
        discount_amount = price * discount / 100
        final_price = price - discount_amount
        print("Discount Amount:", round(discount_amount, 2))
        print("Final Price:", round(final_price, 2))
    else:
        print("Please enter valid values!")
else:
    print("Invalid choice!")
print("\nThank you for using our program!")
