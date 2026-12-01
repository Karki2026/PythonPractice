input_string = 'swiss'

# Create an empty dictionary to count characters
char_dict = {}

# Loop through each character in the string
for char in input_string:

    # Check if the character already exists in dictionary
    if char in char_dict:
        char_dict[char] = char_dict[char] + 1

    else:
        # If character is new, assign count 1
        char_dict[char] = 1

# Loop through the original string
for char in input_string:

    # Check if character appears only once
    if char_dict[char] == 1:

        # Print the first non-repeating character
        print(char)

        # Stop the loop
        break
input_string = 'aabcccccaaa'

# Create an empty list to store compressed characters
comparest = []

# Start counting from 1
count = 1

# Loop through the string starting from index 1
for i in range(1, len(input_string)):

    # Compare current character with previous character
    if input_string[i] == input_string[i - 1]:

        # Increase count if characters are the same
        count = count + 1

    else:
        # Add previous character and its count to the list
        comparest.append(input_string[i - 1] + str(count))

        # Reset count for the new character
        count = 1

# Add the last character and its count
comparest.append(input_string[-1] + str(count))

# Join list elements into one string
output = ''.join(comparest)

# Print final compressed string
print(output)

input_string = 'programming'

# Create an empty list to store unique characters
placeholder = []

# Create an empty set to track duplicate characters
st = set()

# Loop through every character
for char in input_string:

    # Check if character is not already in the set
    if char not in st:

        # Add unique character to the list
        placeholder.append(char)

        # Add character to the set
        st.add(char)

# Convert list into a string
output = ''.join(placeholder)

# Print the result
print(output)

# Loop through numbers from 1 to 15
for i in range(1, 16):

    # Check if number is divisible by both 3 and 5
    if i % 3 == 0 and i % 5 == 0:
        print('FizzBuzz')

    # Check if number is divisible by 5
    elif i % 5 == 0:
        print('Buzz')

    # Check if number is divisible by 3
    elif i % 3 == 0:
        print('Fizz')

    # If none of the conditions match, print the number
    else:
        print(i)
