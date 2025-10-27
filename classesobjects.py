from sys import exception


class car:
    def __init__(self, type, mielage):
        self.type = type
        self.mielage = mielage
    
    def __str__(self):
        return f"{self.type} {self.mielage}"
    
    def printcardetails(self):
        print("car type is ", self.type)
        print("car mielage is ", self.mielage)


class animal:
    def makesound(self):
        print("Animal makes sound")
    

class dog(animal):
     def makesound(self):
        print("dog barks")


class cat(animal):
    def makesound(self):
        try:
            print("cat meows")
            raise TypeError("exception raised from try block")
        except TypeError as e:
            print(e)
        finally:
            print("in finally")


c = cat()
c.makesound()
#d = dog()
#d.makesound()
#a = animal()
#a.makesound()   
#c = car("lexus",'20')
#print(c)
#c.printcardetails()
