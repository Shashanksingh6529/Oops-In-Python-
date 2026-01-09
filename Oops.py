class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Object
s1 = Student("Mogali", 20)
print(s1.name, s1.age)


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

obj = Car("BMW", "X5")
print(obj.brand)




class Calculator:
    def add(self, a, b):
        return a + b

c = Calculator()
print(c.add(5, 10))

class Bank:
    def __init__(self):
        self.__balance = 1000  # private

    def get_balance(self):
        return self.__balance

b = Bank()
print(b.get_balance())

class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

d = Dog()
d.speak()

class A:
    def showA(self):
        print("A")

class B:
    def showB(self):
        print("B")

class C(A, B):
    pass

c = C()
c.showA()
c.showB()


class Parent:
    def display(self):
        print("Parent")

class Child(Parent):
    def display(self):
        print("Child")

c = Child()
c.display()

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side * self.side

s = Square(5)
print(s.area())
