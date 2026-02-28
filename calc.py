num_1 = float(input("Enter fisrt number: "))
operator = input("Enter operator (+, -, *, **, /): ")
num_2 = float(input("Enter second number: "))

if operator == "+":
    output = (f"Answer is: {num_1 + num_2}")

elif operator == "-":
    output = (f"Answer is : {num_1 - num_2}")

elif operator == "*":
    output = (f"Answer is : {num_1 * num_2}")

elif operator == "**":
    output = (f"Answer is : {num_1 ** num_2}")

elif operator == "/":
    output = (f"Answer is : {num_1 / num_2}")

else:            
    output = ("Invalid operator. Please use +, -, *, **, or /." )   

print(output)