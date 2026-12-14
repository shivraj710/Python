name = "shivraj"
print(name.upper());

str1 = "hello "
str2 = "world"
result = str1+str2
print(result)

text = "python is awesome"
new_text = text.replace("awesome" , "great")
print("modified text:" , new_text)
length = len(text)
print("",length)
words = text.split()
print("words:", words)

text1 = "    some space around     "
stripped_text = text.strip()
print("Stripped text:", stripped_text)

substring = "is"
if substring in text:
    print(substring, "found")

