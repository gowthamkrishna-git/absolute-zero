from datetime import datetime

HISTORY_FILE = "conversion_history.txt"


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def display_header():
    """Display the application header."""
    print("\n" + "=" * 45)
    print("ABSOLUTE ZERO".center(45))
    print("Temperature Converter".center(45))
    print("Study of Temperature - Thermometry".center(45))
    print("=" * 45)


def display_menu():
    """Display the main menu options."""
    print("\nMain Menu")
    print("-" * 45)
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. View Conversion History")
    print("4. Search Conversion History")
    print("5. Clear Conversion History")
    print("6. Exit")
    print("-" * 45)


def get_menu_choice():
    """Get the user's menu choice."""
    return input("Enter your choice: ").strip()


def get_temperature(unit):
    """
    Safely get temperature input from the user.

    The function keeps asking until the user enters a valid number.
    """
    while True:
        try:
            temperature = float(input(f"Enter temperature in {unit}: "))
            return temperature
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def format_result(input_value, input_unit, output_value, output_unit):
    """Format the conversion result neatly."""
    return f"{input_value:.2f}°{input_unit} = {output_value:.2f}°{output_unit}"


def get_current_datetime():
    """Return the current date and time in a readable format."""
    return datetime.now().strftime("%d-%m-%Y %I:%M %p")


def is_close(value, target):
    """Check if two temperature values are nearly equal."""
    return abs(value - target) < 0.01


def get_temperature_category(celsius):
    """
    Return a simple explanation based on the Celsius temperature.

    Celsius is used as the common reference because both Fahrenheit and
    Celsius values can be compared easily after conversion.
    """
    if celsius < -273.15:
        return "Physically impossible temperature below absolute zero"

    elif is_close(celsius, -273.15):
        return "Absolute zero - lowest theoretical temperature"

    elif is_close(celsius, -40):
        return "Special point where Celsius and Fahrenheit are equal"

    elif is_close(celsius, 0):
        return "Freezing point of water"

    elif is_close(celsius, 37):
        return "Normal human body temperature"

    elif is_close(celsius, 100):
        return "Boiling point of water"

    elif celsius < 0:
        return "Below freezing temperature"

    elif celsius < 20:
        return "Cold temperature"

    elif celsius < 30:
        return "Moderate room temperature"

    elif celsius < 40:
        return "Warm temperature"

    elif celsius < 80:
        return "Hot temperature"

    else:
        return "Extremely hot temperature"


def create_history_record(result, category):
    """Create a full history record with date, time, result, and category."""
    current_time = get_current_datetime()
    return f"[{current_time}] {result} | Category: {category}"


def load_history():
    """
    Load conversion history from the history file.

    If the file does not exist, return an empty list.
    """
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = file.readlines()

        return [record.strip() for record in history]

    except FileNotFoundError:
        return []


def save_record_to_file(record):
    """Save a single conversion record to the history file."""
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(record + "\n")


def add_to_history(history, record):
    """Add a conversion record to memory and save it permanently."""
    history.append(record)
    save_record_to_file(record)


def show_history(history):
    """Display all previous conversion records."""
    print("\n" + "=" * 45)
    print("CONVERSION HISTORY".center(45))
    print("=" * 45)

    if not history:
        print("No conversions found.")
    else:
        for index, record in enumerate(history, start=1):
            print(f"{index}. {record}")


def search_history(history):
    """Search conversion history using a keyword."""
    print("\n" + "=" * 45)
    print("SEARCH CONVERSION HISTORY".center(45))
    print("=" * 45)

    if not history:
        print("No conversions found. Search is not available.")
        return

    keyword = input("Enter search keyword: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    matching_records = []

    for record in history:
        if keyword in record.lower():
            matching_records.append(record)

    if not matching_records:
        print(f"No matching records found for '{keyword}'.")
    else:
        print(f"\nSearch results for '{keyword}':")
        for index, record in enumerate(matching_records, start=1):
            print(f"{index}. {record}")


def clear_history(history):
    """
    Clear all conversion history records.

    This clears:
    1. The history list
    2. The conversion_history.txt file
    """
    if not history:
        print("\nConversion history is already empty.")
    else:
        history.clear()

        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            file.write("")

        print("\nConversion history cleared successfully.")


def display_conversion_output(result, category):
    """Display conversion result and category explanation."""
    print(f"\nResult: {result}")
    print(f"Category: {category}")


def handle_celsius_to_fahrenheit(history):
    """Handle Celsius to Fahrenheit conversion."""
    celsius = get_temperature("Celsius")
    fahrenheit = celsius_to_fahrenheit(celsius)

    result = format_result(celsius, "C", fahrenheit, "F")
    category = get_temperature_category(celsius)
    record = create_history_record(result, category)

    add_to_history(history, record)
    display_conversion_output(result, category)


def handle_fahrenheit_to_celsius(history):
    """Handle Fahrenheit to Celsius conversion."""
    fahrenheit = get_temperature("Fahrenheit")
    celsius = fahrenheit_to_celsius(fahrenheit)

    result = format_result(fahrenheit, "F", celsius, "C")
    category = get_temperature_category(celsius)
    record = create_history_record(result, category)

    add_to_history(history, record)
    display_conversion_output(result, category)


def main():
    """Run the Absolute Zero application."""
    conversion_history = load_history()

    while True:
        display_header()
        display_menu()

        choice = get_menu_choice()

        if choice == "1":
            handle_celsius_to_fahrenheit(conversion_history)

        elif choice == "2":
            handle_fahrenheit_to_celsius(conversion_history)

        elif choice == "3":
            show_history(conversion_history)

        elif choice == "4":
            search_history(conversion_history)

        elif choice == "5":
            clear_history(conversion_history)

        elif choice == "6":
            print("\nThank you for using Absolute Zero!")
            print("Stay curious. Keep learning.")
            break

        else:
            print("\nInvalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()