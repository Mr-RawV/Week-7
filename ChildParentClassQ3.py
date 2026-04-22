class Person:
    def __init__(self):
        pass

class Male(Person):
    def getGender(self):
        self.gender = "Male"
        return self.gender
class Female(Person):
    def getGender(self):
        self.gender = "Female"
        return self.gender

print(Male().getGender())
print(Female().getGender())