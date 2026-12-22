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
        print ("First non repeating character:", char)
        break
    else:
        print("------------No non-repeating character found--------")


"""Q3
Check if a string is a palindrome.
Example: Input: “madam” Output: True
"""

string = input("Enter a string:")
reverse = ""
for char in string:
    reverse= char + reverse
if string == reverse:
    print("True!")
else:
    print("False!")


"""Q4
Count the frequency of each character in a string.
Example: Input: “hello” Output: h:1 e:1 l:2 o:1
"""

string = ("Hello!!!")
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

"""Q7
Find the second largest number in a list.
Example: Input: [10,20,5,30,25] Output: 25
"""

numbers = [10, 20, 5, 30, 25]
largest = numbers[0]
second_largest = numbers[0]
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num
print(second_largest)

"""Q8
Find all duplicate elements in a list.
Example: Input: [1,2,3,2,4,5,1] Output: [1,2]
"""

numbers = [1, 2, 3, 2, 4, 5, 1]
duplicates = []
unique_numbers = []
for num in numbers:
    if num in unique_numbers:
        if num not in duplicates:
            duplicates.append(num)
    else:
        unique_numbers.append(num)
print (duplicates)

"""Q9
Rotate a list by K positions.
Example: Input: [1,2,3,4,5], K=2 Output: [4,5,1,2,3]
"""

numbers = [1, 2, 3, 4, 5]
k = 2
k = k % len(numbers)
rotated = numbers[-k:] + numbers[:-k]
print(rotated)

"""Q10
Find the intersection of two lists.
Example: Input: [1,2,3,4] [3,4,5,6]
Output: [3,4]
"""

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
intersection = []
for num in list1:
    if num in list2:
        intersection.append(num)
print(intersection)

"""Q11
Count frequency of elements in a list using a dictionary.
Example: Input: [1,2,2,3,3,3] Output: {1:1, 2:2, 3:3}
"""

numbers = [1, 2, 2, 3, 3, 3]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
print(frequency)


"""Q12
Find the key having the maximum value.
Example: {“A”:100,“B”:500,“C”:300}
Output: B
"""

scores = {"A": 100, "B": 500, "C": 300}
max_value = 0
max_key = ""
for key, value in scores.items():
    if value > max_value:
        max_value = value
        max_key = key
print(max_key)

"""Q13
Reverse a dictionary.
Example: {“a”:1,“b”:2}
Output: {1:“a”,2:“b”}
"""

my_dict = {"a": 1, "b": 2}
reversed_dict = {}
for key, value in my_dict.items():
    reversed_dict[value] = key
print(reversed_dict)

"""Q14
Merge two dictionaries.
Example: d1={“a”:1} d2={“b”:2}
Output: {“a”:1,“b”:2}
"""

d1 = {"a": 1}
d2 = {"b": 2}
merged = {}
for key, value in d1.items():
    merged[key] = value
for key, value in d2.items():
    merged[key] = value
print(merged)

"""Q15
Count word frequency in a sentence using dictionary.
Example: Input: “python is good python is easy”
Output: { “python”:2, “is”:2, “good”:1, “easy”:1 }
"""

sentence = "python is good python is easy"
words = sentence.split()
frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print(frequency)

"""Q16
Print the following pattern:
●	   **
"""

print("•  **")


"""Q17
Print multiplication table of a given number.
Example: Input: 5
Output: 5 x 1 = 5 … 5 x 10 = 50"""

num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

"""Q18
Find factorial using for loop.
Input: 5 Output: 120
"""
num = int(input("Enter a number: "))
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print(factorial)

"""Q19
Find all prime numbers between 1 and 100.
"""

for num in range(2, 101):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")

"""Generate Fibonacci series up to N terms.
Example: Input: 8
Output: 0 1 1 2 3 5 8 13
"""

n = int(input("Enter number of terms: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b


"""Q21
Find the first non-repeating number in a list.
Input: [1,2,3,4,5,1,2,3]
Output: 4
"""

from collections import Counter
def first_non_repeating(nums):
  counts = Counter(nums)
  for num in nums:
    if counts[num] == 1:
      return num
  return None
nums = [1, 2, 3, 4, 5, 1, 2, 3]
print(first_non_repeating(nums))

"""Q22
Find the Nth non-repeating number in a list.
Input: [1,2,3,4,5,1,2,3] N = 2
"""

from collections import Counter

def nth_non_repeating(nums, n):
  if n <= 0:
    return None

  counts = Counter(nums)
  seen_unique = 0

  for num in nums:
    if counts[num] == 1:
      seen_unique += 1
      if seen_unique == n:
        return num

  return None


nums = [1, 2, 3, 4, 5, 1, 2, 3]
print(nth_non_repeating(nums, 2))

"""Q23
Check whether two strings are anagrams.
Input: “listen” “silent”
Output: True
"""

from collections import Counter

def are_anagrams(s1, s2):
  # Optional normalization: s1 = s1.replace(" ", "").lower()
  if len(s1) != len(s2):
    return False
  return Counter(s1) == Counter(s2)

print(are_anagrams("listen", "silent"))

"""Find missing number from array.
Input: [1,2,3,5]
Output: 4
"""

def find_missing_number(arr):
  n = len(arr) + 1
  expected_sum = n * (n + 1) // 2
  return expected_sum - sum(arr)
print(find_missing_number([1, 2, 3, 5]))

"""Q25
Find top occurring element in a list.
Input: [1,2,2,3,3,3,4]
Output: 3
Bonus: Explain the difference between:
●	List vs Tuple
●	Dictionary vs Set
●	Shallow Copy vs Deep Copy
●	is vs ==
●	append() vs extend()
"""

from collections import Counter
def top_occurring(items):
  if not items:
    return None
  counts = Counter(items)
  return max(counts, key=counts.get)
nums = [1, 2, 2, 3, 3, 3, 4]
print('-------',top_occurring(nums),'-----------')






