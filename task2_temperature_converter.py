def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

temp = float(input("Enter temperature value: "))
unit = input("Enter unit (C for Celsius, F for Fahrenheit): ").strip().upper()

if unit == "C":
    print("Converted temperature:", celsius_to_fahrenheit(temp), "F")
elif unit == "F":
    print("Converted temperature:", fahrenheit_to_celsius(temp), "C")
else:
    print("Invalid unit entered.")