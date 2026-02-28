for box in range(10):
    print(box) # This will print numbers from 0 to 9, as the range function generates numbers starting from 0 up to, but not including, the specified number (10 in this case).

print("====================")
start = 1
end = 10
while(start <= end):
    print(start)
    start += 1 # This will print numbers from 1 to 10, as the while loop continues to execute as long as the condition (start <= end) is true, and the start variable is incremented by 1 in each iteration.
print("====================")


print("====================")
for num in range(1, 11):
    if num == 5:
        break # This will stop the loop when num is equal to 5, so it will print numbers from 0 to 4 and then exit the loop.
    print(num)
else:
        print("loop finished") # This will print "loop finished" only if the loop completes without being broken.
print("====================")

pen = { 
    "brand": "Parker",
    "color": "blue",
    "price": 15.99
}
print(pen["brand"]) # This will print "Parker", which is the value associated with the key "brand" in the pen dictionary.   
print(pen["color"]) # This will print "blue", which is the value associated with the key "color" in the pen dictionary.
print(pen["price"]) # This will print 15.99, which is the value associated with the key "price" in the pen dictionary.


for letter in "Hello":
    print(letter)

print("====================")
for num in range(7):
    print(num)
else:
    print("loop finished!") # This will print numbers from 0 to 6, and then print "loop finished!" after the loop completes, since the else block is executed when the loop finishes normally without a break statement.    
print("====================")    



numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num # This will calculate the sum of all numbers in the list, resulting in a total of 15.      
print(f"Total: {total}")


"""
GREY AREA ????

vowels = ["a", "e", "i", "o", "u" ]
vowel_count = 0
user_input = input("Enter a word: ")
for letter in user_input:
     if(letter in vowels):
          print

"""


