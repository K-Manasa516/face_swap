def is_palindrome(word)->bool:
    word = word.replace(" ","").lower()
    return word == word[::-1]
#“Start from the last character and keep moving backward until you reach the first character.”
string = input("enter the string ")
if is_palindrome(string):
    print(f"{string} is palindrome")
else :
    print(f"{string} is not palindrome")
