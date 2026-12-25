# Command-Line Unit Converter

A Python command-line unit converter supporting:
- Kilometers to Miles (`km * 0.621371`)
- Kilograms to Pounds (`kg * 2.20462`)
- Celsius to Fahrenheit (`c * 9 / 5 + 32`)

## How to Run

```bash
python converter.py
```

## Sample Run

```text
Unit Converter
1. Kilometers to Miles
2. Kilograms to Pounds
3. Celsius to Fahrenheit
0. Exit
Choose an option: 1
Enter distance in km: abc
Invalid input. Please enter a numeric value.
Enter distance in km: 10
10.00 km = 6.21 miles

Unit Converter
1. Kilometers to Miles
2. Kilograms to Pounds
3. Celsius to Fahrenheit
0. Exit
Choose an option: 9
Invalid option. Please choose 1, 2, 3, or 0.

Unit Converter
1. Kilometers to Miles
2. Kilograms to Pounds
3. Celsius to Fahrenheit
0. Exit
Choose an option: 3
Enter temperature in °C: 25
25.00 °C = 77.00 °F

Unit Converter
1. Kilometers to Miles
2. Kilograms to Pounds
3. Celsius to Fahrenheit
0. Exit
Choose an option: 0
Goodbye!
```
