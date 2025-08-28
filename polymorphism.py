class Animal:
    def move(self):
        print("The animal moves in some way...")


class Dog(Animal):
    def move(self):
        print(" The dog runs happily!")


class Bird(Animal):
    def move(self):
        print(" The bird flies high in the sky!")


class Fish(Animal):
    def move(self):
        print(" The fish swims in the water!")


# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
