# Write a program to create two classes Dog and Cat, with the same attributes 
# - (name and age) and 
# methods - (info and make_sound). 
# Create different objects for each class and pass the parameters. 
# Showcase the concept of polymorphism in this program.
class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)
    def make_sound(self):
        print("The dog is barking")
class Cat:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def info(self):
        print(self.name,self.age)
    def make_sound(self):
        print("The cat is meowing")
d=Dog("German Sheperd","4 years old")
c=Cat("Pershan cat","2 years old")
d.info()
d.make_sound()
c.info()
c.make_sound()