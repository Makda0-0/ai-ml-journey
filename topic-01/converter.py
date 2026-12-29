

for i in range(1,3):
      print("\n1. km to miles")
      print("2. C to F")
      print("3. kg to lb")


      choice = input("Pick 1-3: ")

      if choice == "1":
            km = float(input("Enter distance in km: "))
            miles = km * 0.621371
            print(f"{km} km is equal to {miles} miles.")

      elif choice == "2":
            celsius = float(input("Enter temperature in Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            print(f"{celsius}°C is equal to {fahrenheit}°F.")

      elif choice == "3":
            kg = float(input("Enter weight in kg: "))
            lb = kg * 2.20462
            print(f"{kg} kg is equal to {lb} lb.")
      else:
            print("Invalid choice.")
