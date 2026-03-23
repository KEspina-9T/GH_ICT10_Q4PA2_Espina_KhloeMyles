# Object Oriented Programming
from pyscript import display, document # type: ignore (quick fix feature)


'''class Section: 
    def __init__(self, numstudents, name, level, adviser):
        self.numstudents = numstudents #attributes
        self.name = name #attributes
        self.level = level #attributes
        self.adviser = adviser #attributes


# instantiating an object
section1 = Section(24, 'Topaz', 10, 'Mr. Cortez')
section2 = Section(25, 'Sapphire', 10, 'Mr. De Guzman')

display(f'{section1.level}-{section1.name} is part of Red Bulldogs', target='output')
display(f'{section2.level}-{section2.name} is part of Green hornies', target='output')'''


class Dog:
    def __init__(self, breed, age, name, owner):
        self.breed = breed
        self.name = name
        self.age = age 
        self.owner = owner
    def bark(self):
        display('Arf'*3, target='output')

dog1 = Dog('Shih tzu', 4, 'Mimi', 'Khloe')
dog1.bark()

dog2 = Dog('American Bully', 1, 'Mari', 'Skyler')

display(f'{dog1.name} is owned by {dog1.owner}', target='output')
display(f'{dog2.name} is owned by {dog2.owner}', target='output')

# creating a child class
def dog_breed(e):

    class Pekingese(Dog):
        pass
    breed = document.getElementById('input1').value
    age = document.getElementById('input2').value
    name = document.getElementById('input3').value
    owner = document.getElementById('input4').value
    dog1 = Pekingese(breed, age, name, owner)
    display(f'{dog1.name}, who is {dog1.age} years old, is owned by {dog1.owner}', target='output')




