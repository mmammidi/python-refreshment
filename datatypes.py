
def writename(name):
    print(name)

#use *args paramter
def sum(*args):
    total=0
    for _ in args:
        total = total + _
    
    print(total)

def kwargstest(**kwargs):
    for name, value in kwargs.items():
        print(name, value)


def datatypestest():
    namesList = [10,20,30]
    print(namesList)

    namesTuple = ("madhava","john","sam")
    print(namesTuple)

    namesdictonary = {"name":"madhava","age":52,'city':"austin"}
    print(namesdictonary)

    namesSet = {"madhava","john","sam"}
    print(namesSet)

def positionarguments(name,age,city="austin"):
    print("name is ", name)
    print("age is ", age)
    print("city is ", city)




positionarguments("madhava",52,"newyork")
#positionarguments(name="madhava",age=52)
#positionarguments(name="madhava",age=52,city="newyork")
#datatypestest()
#kwargstest(name="madhava",age=52,city="austin")
#sum(10,11,12,13)
#writename("Name is John")

