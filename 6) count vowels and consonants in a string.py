def count_vowels_consonants(word):
    vowel_count = 0
    consonant_count = 0
    vowels = "aeiouAEIOU"
    for char in word :
        if char.isalpha():
            if char in vowels :
                vowel_count += 1
            else :
                consonant_count += 1
    return vowel_count,consonant_count
string = input("enter the string ")
v,c = count_vowels_consonants(string)
print(f"number of vowels in {string} is {v}")
print(f"number of consonats in {string} is {c}")
    
