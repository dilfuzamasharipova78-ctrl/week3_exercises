print("\n--- Movie Ticket Pricer ---")
age = int(input("How old are you? "))
if 0 <= age <= 13:
    print("You fall into the 'Children' category")   
    print("Your ticket price: $8")
    
elif 13 < age < 65:
    print("You fall into the 'Adult' category")
    print("Your ticket price is: $15")

elif 64 < age:
      print("You fall into the 'Seniors' category")
      print("Your ticket price: $10")

