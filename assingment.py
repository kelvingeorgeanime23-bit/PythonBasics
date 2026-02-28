# Task 1
name = input("Please enter your name: ")
marks = int(input("Please enter your marks: "))
age = int(input("Please enter your age: "))
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
else:
    print("Fail")

# Task 2: Print all numbers between 1 and 30 ,print only numbers that are divisible by 3 and count how many numbers are divisible by 3.
count = 0       
for i in range(1, 31):
    if i % 3 == 0:
        print(i)
        count += 1
print(f"Count of numbers divisible by 3: {count}")

# Task 4: create a list of 5 integer numbers and write a function that returns the sum of all the numbers in the list and returns the largest number in the list.
numbers = [10, 25, 5, 30, 15]
def sum_and_max(numbers_list):
    total = sum(numbers_list)
    max_num = max(numbers_list)
    return total, max_num
sum_result, max_result = sum_and_max(numbers)
print(f"Sum: {sum_result}, Max: {max_result}")

