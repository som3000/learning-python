class Animal:
    location= "Earth"

    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Some Animal sound follows")

class Dog(Animal):
    def speak(self):
        super().speak()
        print("Woof! from Dog class -> "+ self.location)
    
# a = Animal("Dog")
# a.speak()

dog = Dog("Buddy")
dog.speak()
