import json
from os import name


class profile:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city
    

prf = profile("madhava",52,"austin")
jsons_string = json.dumps(prf.__dict__)
print(jsons_string)

newprf = json.loads(jsons_string)
print(newprf["name"])
        