import sys


x = input("Enter a value: ")


print("Data type:", type(x))

print("Memory address:", id(x))


print("Size in bytes:", sys.getsizeof(x))