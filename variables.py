# variables.py

print("Python is running successfully!\n")

# 1️⃣ Different Data Types
integer_num = 10
float_num = 3.14
string_value = "Divya"
boolean_value = True

print("Integer:", integer_num)
print("Float:", float_num)
print("String:", string_value)
print("Boolean:", boolean_value)

print("\n---------------------\n")

# 2️⃣ Swap Two Numbers
x = 5
y = 20
print("Before Swapping:", x, y)

x, y = y, x
print("After Swapping:", x, y)

print("\n---------------------\n")

# 3️⃣ Type Conversion
num_string = "25"
converted_num = int(num_string)
print("String to Integer:", converted_num + 5)

print("\n---------------------\n")

# 4️⃣ Simple Interest Calculation
principal = 1000
rate = 5
time = 2

simple_interest = (principal * rate * time) / 100
print("Simple Interest:", simple_interest)

print("\nProgram Completed Successfully ✅")
