# Absolute Zero

## Temperature Converter Console Application

**Absolute Zero** is an intermediate-level Python console application developed as part of the Cognifyz Technologies task: **Build a Temperature Converter Program**.

The application allows users to convert temperatures between Celsius and Fahrenheit. It also includes input validation, permanent conversion history, date and time tracking, search functionality, and temperature category explanations.

---

## Objective

The objective of this project is to enable users to input temperatures and choose the conversion direction between Fahrenheit and Celsius.

The program follows these key requirements:

* Accept temperature input from the user
* Convert Celsius to Fahrenheit
* Convert Fahrenheit to Celsius
* Allow users to choose the conversion direction
* Test the program with different input values

---

## Features

* Celsius to Fahrenheit conversion
* Fahrenheit to Celsius conversion
* Menu-driven console interface
* Input validation using try-except
* Error handling for invalid values
* Permanent conversion history using file handling
* Date and time tracking for every conversion
* Temperature category explanation
* Search conversion history
* Clear conversion history
* Clean function-based code structure

---

## Advanced Features Added

This project goes beyond a basic temperature converter by including:

### 1. Permanent History

All conversion records are saved in a text file named `conversion_history.txt`.

### 2. Date and Time Tracking

Each conversion record includes the exact date and time of conversion.

Example:

```text
[11-07-2026 10:30 AM] 37.00°C = 98.60°F | Category: Normal human body temperature
```

### 3. Temperature Category Explanation

The program explains the meaning of certain temperature values.

Examples:

* `0°C` - Freezing point of water
* `37°C` - Normal human body temperature
* `100°C` - Boiling point of water
* `-273.15°C` - Absolute zero
* Below `-273.15°C` - Physically impossible temperature

### 4. Search History

Users can search previous conversion records using keywords such as:

* normal
* boiling
* freezing
* absolute
* hot
* cold
* Celsius
* Fahrenheit

---

## Technologies Used

* Python
* File Handling
* DateTime Module
* Console Input/Output
* Functions
* Lists
* Conditional Statements
* Loops
* Exception Handling

---

## Project Structure

```text
absolute_zero/
│
├── absolute_zero.py
├── conversion_history.txt
├── README.md
└── requirements.txt
```

---

## How to Run the Project

### Step 1: Clone the Repository

```bash
git clone <your-repository-link>
```

### Step 2: Open the Project Folder

```bash
cd absolute_zero
```

### Step 3: Run the Python File

```bash
python absolute_zero.py
```

For some systems, use:

```bash
python3 absolute_zero.py
```

---

## Menu Options

```text
========== ABSOLUTE ZERO ==========
Temperature Converter 
Study of Temperature - Thermometry
=============================================

Main Menu
---------------------------------------------
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. View Conversion History
4. Search Conversion History
5. Clear Conversion History
6. Exit
---------------------------------------------
```

---

## Sample Output

```text
Enter your choice: 1
Enter temperature in Celsius: 37

Result: 37.00°C = 98.60°F
Category: Normal human body temperature
```

History record:

```text
[11-07-2026 10:30 AM] 37.00°C = 98.60°F | Category: Normal human body temperature
```

---

## Test Cases

| Test Case             |  Input | Expected Output |
| --------------------- | -----: | --------------: |
| Celsius to Fahrenheit |    0°C |         32.00°F |
| Celsius to Fahrenheit |  100°C |        212.00°F |
| Celsius to Fahrenheit |   37°C |         98.60°F |
| Celsius to Fahrenheit |  -40°C |        -40.00°F |
| Fahrenheit to Celsius |   32°F |          0.00°C |
| Fahrenheit to Celsius |  212°F |        100.00°C |
| Fahrenheit to Celsius | 98.6°F |         37.00°C |
| Fahrenheit to Celsius |  -40°F |        -40.00°C |

---

## Temperature Category Test Cases

|   Celsius Value | Category                                              |
| --------------: | ----------------------------------------------------- |
|       -273.15°C | Absolute zero - lowest theoretical temperature        |
| Below -273.15°C | Physically impossible temperature below absolute zero |
|           -40°C | Special point where Celsius and Fahrenheit are equal  |
|             0°C | Freezing point of water                               |
|            37°C | Normal human body temperature                         |
|           100°C | Boiling point of water                                |

---

## Concepts Learned

Through this project, the following programming concepts were practiced:

* Python functions
* User input handling
* Mathematical operations
* Conditional statements
* Loops
* Lists
* File handling
* Exception handling
* Date and time formatting
* Search logic
* Console application design

---

## Future Enhancements

Possible future improvements include:

* Add Kelvin conversion
* Export history as CSV
* Add graphical user interface
* Add unit testing with pytest
* Create an executable file using PyInstaller
* Deploy the app on Replit

---

## Author

**Gowtham Krishna**

Project: Absolute Zero
Task: Temperature Converter Program
Platform: Cognifyz Technologies
