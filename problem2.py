print("\n--- Running Total Calculator ---")
print("Enter numbers to add them up. Type 'done' to see the total.")

total = 0
while True:
    user_input = input('enter a number or done: ')
    if user_input == "done": 
        break
    num = float(user_input)
    total = total + num
    print(f"current total: {total}")

print("\n--- Final Calculation ---")
print(f"The final sum of all numbers is: {total}")
