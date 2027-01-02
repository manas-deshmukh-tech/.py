import re
text = input("Enter a sentence: ")
word = input("Enter word to find: ")
replace_word = input("Enter replacement word: ")
pattern = r'\b' + re.escape(word) + r'\b'
new_text = re.sub(pattern, replace_word, text, flags=re.IGNORECASE)
print("Original Text:", text)
print("Updated Text:", new_text)
