class Student:
    def __init__(self, full_name, roll_number):
        self.name=full_name
        self.roll_number=roll_number
        name_pieces = full_name.split(" ")
        self.first_name=name_pieces[0]
        self.last_name=name_pieces[-1]
    def display(self):
        print("Name:",self.name)
        print("First Name:",self.first_name)
        print("Last Name:",self.last_name)
        print("Roll Number:",self.roll_number)
    def setAge(self,age):
        self.age=age
    def getAge(self):
        return self.age
    def setMarks(self,marks):
        self.marks=marks
    def getMarks(self):
        return self.marks

if __name__ == "__main__":
    student1 = Student("Ravi Karki", 1)
    student1.display()
    student1.setAge(25)
    student1.setMarks(85)
    print("Age:",student1.getAge())
    print("Marks:",student1.getMarks())