#import necessary packages
from abc import ABC, abstractmethod
#crete a base class
class Animal(ABC):

    #abstract method
    #should be implemented by all sub-classes
    def move(self):
        pass

#sub classes
class Human(Animal):

    def move(self):
        print("I can walk and run")

class Snake(Animal):

    def move(self):
        print("I can slither")

class Lion(Animal):

    def move(self):
        print("I can roar")

class Dog(Animal):

    def move(self):
        print("I can bark")

#driver code
R = Human()
R.move()

K = Snake()
K.move()

R = Dog()
R.move()

K = Lion()
K.move()