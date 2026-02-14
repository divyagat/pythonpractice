# loops.py

print("Loop Practice Started\n")

# 1️⃣ Print numbers 1 to 10
for i in range(1, 11):
    print(i)

print("\nEven Numbers (1-20):")
# 2️⃣ Print even numbers
for i in range(1, 21):
    if i % 2 == 0:
        print(i)

print("\nMultiplication Table of 5:")
# 3️⃣ Multiplication table
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

print("\nSum of first 100 numbers:")
# 4️⃣ Sum
print(sum(range(1, 101)))

print("\nLoop Practice Completed ✅")
