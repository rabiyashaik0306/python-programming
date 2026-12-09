def count_vowels(s):
    return sum(map(s.lower().count,"aeiou"))
input_string="Hello,World!"
print("number of vowels:",count_vowels(input_string))
