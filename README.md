# Interactive Personal Data Collector

A simple Python program that collects basic personal information from the user, displays the collected data, and calculates the user's approximate birth year.

## Features

- Collects the user's:
  - Name
  - Age
  - Height in meters
  - Favorite number
- Displays the collected information
- Shows the Python data type of each value
- Shows the memory address of each value using `id()`
- Calculates the approximate birth year using the current year and age

## Requirements

- Python 3.x

No external libraries or packages are required.

## How to Run

1. Save the Python code in a file, for example:

   ```bash
   personal_data_collector.py
   ```

2. Open a terminal or command prompt.

3. Run the program using:

   ```bash
   python personal_data_collector.py
   ```

   On some systems, you may need to use:

   ```bash
   python3 personal_data_collector.py
   ```

## Example Run

```text
.......Welcome to the Interactive Personal Data Collector .....

Please Enter your name : John
Please Enter your Age : 20
Please Enter your height in meters : 1.75
Please Enter your favourite number : 7

......Thank you! Here Is the information we collected ......

Name :  John  / Type <class 'str'>
Memory Address :  140704123456789

Age :  20  / Type <class 'int'>
Memory Address :  140704123456790

Height :  1.75  / Type <class 'float'>
Memory Address :  140704123456791

Favourite number :  7  / Type <class 'int'>
Memory Address :  140704123456792

Enter the current year : 2026
Yor Birth year is :  2006

Thank you for using the personal Data Collector . Goodbye!
```

## Data Types Used

| Variable | Data Type | Purpose |
|---|---|---|
| `a` | `str` | Stores the user's name |
| `b` | `int` | Stores the user's age |
| `c` | `float` | Stores the user's height in meters |
| `d` | `int` | Stores the user's favorite number |
| `current_year` | `int` | Stores the current year and calculates birth year |

## How It Works

- `input()` reads user input as a string.
- `int()` converts age, favorite number, and current year into integers.
- `float()` converts height into a decimal number.
- `type()` displays the data type of each variable.
- `id()` displays the memory address of each variable.
- The birth year is calculated as:

```python
birth_year = current_year - age
```

## Important Notes

- The memory address shown by `id()` can change every time the program runs.
- The birth year calculation assumes the user has already had their birthday in the current year.
- If the user enters invalid input, such as text instead of a number for age, the program may show an error.

## Future Improvements

- Add error handling using `try` and `except`
- Validate that age and height are positive numbers
- Format output more neatly using f-strings
- Calculate the exact birth year based on date of birth
- Save collected data to a file

## License

This project is for educational purposes.
