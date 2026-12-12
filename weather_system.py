
print("===== WEATHER SYSTEM =====")

city = input("Enter your city name: ")
temperature = float(input("Enter temperature in Celsius: "))

print("\nCity:", city)
print("Temperature:", temperature, "°C")

if temperature >= 35:
    print("Weather: Very Hot ")

elif temperature >= 25:
    print("Weather: Warm ")

elif temperature >= 15:
    print("Weather: Pleasant ")

else:
    print("Weather: Cold ")

print("==========================")
