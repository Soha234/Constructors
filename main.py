class Person:
    def __init__(self, name):
        self.name = name
        print(f"{self.name} created")

    def __del__(self): #Destructor
        print(f"{self.name} is being destroyed!")
        
#Creating and deleting and deleting an Object

p1 = Person("Bob")
del p1
