def reversed_string(string):
    reversed_string = ""
    for char in string :
        reversed_string = char + reversed_string
    return reversed_string
word = input("enter the word you wanted to reverse ")
print(f"the reversed string of {word} is {reversed_string(word)}")
