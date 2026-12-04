"""Merge Two Dictionaries
Write a Python function to merge two dictionaries.
Input: {'a': 1, 'b': 2}, {'b': 3, 'c': 4}
Output: {'a': 1, 'b': 3, 'c': 4}"""

def merge_dict(dict1, dict2):
    dict1.update(dict2)
    return dict1
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
result = merge_dict(dict1, dict2)
print(result)

"""Reverse a String
Question: Write a function to reverse a given string.
Example:
Input: 'hello'
Output: 'olleh'"""

def reverse_string(string):
    reverse = ""
    for char in string:
        reverse = char + reverse
    return reverse
result = reverse_string("hello")
print(result)

"""Check if a String is a Palindrome
Question: Determine whether a given string is a palindrome (the same forward and backward).
Example:
Input: 'madam'
Output: True"""

def is_palindrome(string):
    reverse = ""
    for char in string:
        reverse = char + reverse
    if string == reverse:
        return True
    else:
        return False
result = is_palindrome("madam")
print(result)

"""Find the Missing Number in a List
Question: Given a list of numbers from 1 to n with one number missing, find the missing number.
Example:
Input: [1, 2, 4, 5]
Output: 3"""

def find_missing(numbers):
    n = len(numbers) + 1
    total = n * (n + 1) // 2
    actual_sum = sum(numbers)
    missing = total - actual_sum
    return missing
numbers = [1, 2, 4, 5]
result = find_missing(numbers)
print(result)



