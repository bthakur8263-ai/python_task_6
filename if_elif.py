# 1. String Example
password = "Badal_2711"

if len(password) <= 8:
    print("Status: Weak")
elif "_" in password:
    print("Status: Strong ")
else:
    print("Status: Medium")
print('_' * 20)

# 2. Numeric Example
age = 66

if age <= 13:
    print("Category: Child")
elif age < 20:
    print("Category: Teenager")
elif age < 65:
    print("Category: Adult")
else:
    print("Category: Senior")
print('_' * 20)

# 3. List Example
shopping_list = ["Milk","Soap","Bread","Butter"]

if not shopping_list:
    print("Your cart is empty.")
elif "Milk" in shopping_list:
    print("Milk is in the cart.")
else:
    print("Cart has items, but no milk.")
print('_' * 20)

    # 4. Dictionary Example
user_profile = {"fruit":"banana"}

if user_profile["fruit"] == "Apple":
    print("Access: very good")
elif user_profile["fruit"] == "Orange":
    print("Access: good")
elif user_profile["fruit"] == "Banana":
    print("Access: Average")
else:
    print("Access: Standard User")
print('_' * 20)

    # 5. set Example
tags = {"powerbi","data"}

if "ai" in tags:
    print("Language: ai")
elif tags.intersection({"python", "coding"}):
    print("Language: Web or Scripting")
elif "powerbi" in tags:
    print("Language: Data Visualization")
elif "excel" in tags:
    print("Language: Spreadsheet")
else:
    print("Language: Unknown")
print('_' * 20)

# 6. Tuple Example
# (City, Forecast)
weather = ("London", "Rainy")

if weather[1] == "Sunny":
    print("Don't forget your sunglasses!")
elif weather[1] == "Rainy":
    print("Remember to take an umbrella.")
elif weather[1] == "Snowy":
    print("Time to build a snowman!")
else:
    print("Check the local forecast for more details.")
print('_' * 20)