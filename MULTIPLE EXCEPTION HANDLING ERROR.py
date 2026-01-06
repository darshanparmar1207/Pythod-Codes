try:
    print(x/y)
except NameError:
    print("variable x is not difined")
except ValueError:
    print("is't not a integer value")
except ZeroDivisionError:
    print("can not divied by zero")