largest_number = int(input("Enter largest number:"))
smallest_number = int(input("Enter smallest number:"))

while smallest_number > 0:
    store = smallest_number
    smallest_number=largest_number%smallest_number
    largest_number=store

print("The HCF is:",largest_number)