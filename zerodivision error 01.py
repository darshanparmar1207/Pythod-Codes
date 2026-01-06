a = 0
b = 0

try:
    
    c = a/b
    print(c)
    
except ZeroDivisionError as error:
    print(error)
finally:
    print("finishing up")