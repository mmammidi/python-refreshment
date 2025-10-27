from typing import List

class util:
    @staticmethod
    def add(num1,num2):
        return num1 + num2


#print(util.add(1,2))

def decorator(func):
    def wrapper(*args, **kwargs):
        print('before function call')
        result = func(*args, **kwargs)
        print("after function call")
        return result
    return wrapper

@decorator
def greetname(name):
    print(name)

def typestring(name: str) -> str:
    return name


def listtest(listitems: list) -> list:
    return [n * 2 for n  in listitems]

print(listtest([2,4,6,8,10]))
#print(typestring("hello madhava"))

#greetname("madhava")



