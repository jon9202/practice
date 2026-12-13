# Dun __builtins__, __init__
message = "PYTHON: Everything is object!"
print(message)
result = type(message)
print("result:", result)


''' In PYTHON, there are builtin tools:
(1) Types > int, float, str, list, dic
(2) Function > print(), len(), input(), type() str() int()
(3) CONSTANTS > TRUE, FALSE, NONE
'''

print(dir(__builtins__))
