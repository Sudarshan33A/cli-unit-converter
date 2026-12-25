def km_to_miles(km):
    return km * 0.621371


def kg_to_pounds(kg):
    return kg * 2.20462


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def main():
    while True:
        print("\nUnit Converter")
        print("1. Kilometers to Miles")
        print("2. Kilograms to Pounds")
        print("3. Celsius to Fahrenheit")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            km = get_float_input("Enter distance in km: ")
            print(f"{km:.2f} km = {km_to_miles(km):.2f} miles")
        elif choice == "2":
            kg = get_float_input("Enter weight in kg: ")
            print(f"{kg:.2f} kg = {kg_to_pounds(kg):.2f} lbs")
        elif choice == "3":
            c = get_float_input("Enter temperature in °C: ")
            print(f"{c:.2f} °C = {celsius_to_fahrenheit(c):.2f} °F")
        else:
            print("Invalid option. Please choose 1, 2, 3, or 0.")


if __name__ == "__main__":
    main()
