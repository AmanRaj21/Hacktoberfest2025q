# Take input from user
nums = input("Enter numbers separated by spaces: ")

# Convert to list of integers
nums = list(map(int, nums.split()))

# Find odd numbers
odds = [n for n in nums if n % 2 != 0]

print("Odd numbers are:", odds)
