
from abc import ABC, abstractmethod
import math

class Vehicle:
    def move(self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"

class Bike(Vehicle):
    def move(self):
        return "Bike is riding"

class Shape:
    def calculate_area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def calculate_area(self):
        return self.width * self.height

def total_area(shapes):
    return sum(shape.calculate_area() for shape in shapes)

class ShapeBase:
    def __init__(self):
        pass
    def calculate_area(self):
        return 0

class RectangleDerived(ShapeBase):
    def __init__(self, width, height):
        super().__init__()
        self.width = width
        self.height = height
    def calculate_area(self):
        super().__init__()
        return self.width * self.height

class Dog:
    def make_sound(self):
        return "Woof"

class Cat:
    def make_sound(self):
        return "Meow"

def process_sound(sound_object):
    return sound_object.make_sound()

class FileHandler(ABC):
    @abstractmethod
    def read(self):
        pass
    @abstractmethod
    def write(self, data):
        pass

class TextFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename
    def read(self):
        with open(self.filename, "r") as f:
            return f.read()
    def write(self, data):
        with open(self.filename, "w") as f:
            f.write(data)

class BinaryFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename
    def read(self):
        with open(self.filename, "rb") as f:
            return f.read()
    def write(self, data):
        with open(self.filename, "wb") as f:
            f.write(data)

if __name__ == "__main__":
    pass
