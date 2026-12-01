class coffeecup:
    def __init__(self, drink_name, size):
        self.drink_name = drink_name
        self.size_size = size

    def describe(self):
        return f"{self.drink_name} - {self.size_size.capitalize()}"

cup1 = coffeecup("Latte", "large")
print(cup1.describe())



class book:
    def _init_(self, title, author):
     self.title = title
     self.auther = author
     self.is_checked_out = False


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_checked_out = False

    def checkout(self):
        self.is_checked_out = True
        print("Book is checked out")

    def return_book(self):
        self.is_checked_out = False
        print("Book is returned")

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Checked out:", self.is_checked_out)


obj = Book("Python", "John")

obj.display()

obj.checkout()
obj.display()

obj.return_book()
obj.display()

class PetFeeder:
    def __init__(self, pet_name):
        self.pet_name = pet_name
        self.meals_fed = 0

    def feed(self):
        self.meals_fed += 1
        return self.meals_fed

p1 = PetFeeder("Tommy")

print(p1.feed())
print(p1.feed())
print(p1.feed())



class Thermostat:
    def __init__(self, room_name, temperature):
        self.room_name = room_name
        self.temperature = temperature
    def raise_temp(self, amount):
        self.temperature += amount

    def lower_temp(self, amount):
        self.temperature -= amount

t = Thermostat("Bedroom", 25)

t.raise_temp(5)
print("Temperature:", t.temperature)

t.lower_temp(2)
print("Temperature:", t.temperature)



class ShoppingCart:
    def __init__(self):
        self.items = []
    def add_item(self, name):
        self.items.append(name)
    def item_count(self):
        return len(self.items)
s = ShoppingCart()

s.add_item("Apple")
s.add_item("Milk")
s.add_item("Bread")

print("Items:", s.items)
print("Total Items:", s.item_count())