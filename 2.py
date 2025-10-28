# Ask the user to enter the temperature in Fahrenheit
fahrenheit = float(input("Enter the temperature in Fahrenheit (°F): "))

# Convert Fahrenheit to Celsius
celsius = (fahrenheit - 32) * 5 / 9

# Convert Fahrenheit to Kelvin
kelvin = celsius + 273.15

# Print the results
print(f"The temperature in Celsius is: {celsius:.2f}°C")
print(f"The temperature in Kelvin is: {kelvin:.2f}K")
