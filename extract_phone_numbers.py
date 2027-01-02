import re
text = input("Enter a paragraph: ")
pattern = r'\b\d{10}\b'
numbers = re.findall(pattern, text)
if numbers:
    print("Phone Numbers Found:")
    for number in numbers:
        print(number)
else:
    print("No Phone Numbers Found")
