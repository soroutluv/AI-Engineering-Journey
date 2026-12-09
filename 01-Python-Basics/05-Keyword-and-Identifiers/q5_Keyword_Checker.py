# Keyword Checker: Write a small script using keyword.iskeyword() to check 
# whether "pass", "hello", "lambda", and "data" are reserved keywords.
# Approach: pass the values and check whether the passed value is keyword or not .
import keyword
print(keyword.iskeyword("pass"))
print(keyword.iskeyword("hello"))
print(keyword.iskeyword("lambda"))
print(keyword.iskeyword("data"))