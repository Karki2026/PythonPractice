"""Q1
Write a program to reverse a string without using slicing.
Example: Input: “python” Output: “nohtyp”
"""
string = input("Enter a string: ")
reverse =""
for char in string:
    reverse = char + reverse
print ("Reversed string:", reverse)


"""Q2
Find the first non-repeating character in a string.
Example: Input: “programming” Output: “p”
"""
string = input("Enter a string:")
for char in string:
    if string.count(char) == 1:
        print ("First non-repeating character:", char)
        break
    else:
        print("No non-repeating character found")


"""Q3
Check if a string is a palindrome.
Example: Input: “madam” Output: True
"""
string = input("Enter a string:")
reverse = ""
for char in string:
    reverse= char + reverse
if string == reverse:
    print("True")
else:
    print("False")


"""Q4
Count the frequency of each character in a string.
Example: Input: “hello” Output: h:1 e:1 l:2 o:1
"""
string =("Hello")
frequency = {}
for char in string:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1
for char, count in frequency.items():
    print(char, ":", count)


"""Q5
Remove duplicate characters from a string while preserving order.
Example: Input: “programming” Output: “progamin”
"""
string = "programming"
result = ""
for char in string:
    if char not in result:
        result = result + char
print(result)

"""Q6
Remove duplicates from a list without using set().
Example: Input: [1,2,2,3,4,4] Output: [1,2,3,4]
"""
numbers = [1, 2, 2, 3, 4, 4]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print (unique)