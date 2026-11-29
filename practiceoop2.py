class bankAccount():
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance

    def deposit(self,amount):
        self.__balance +=amount
        print("deposit:", amount)    

    def withdraw(self, amount):
        self.__balance -=amount
        print("withdrawn:", amount) 

    def display_balance(self):
        print("Account name:", self.name)
        print("balance in:", self.__balance) 

b1= bankAccount("samarth",4000)

b1.display_balance()
b1.deposit(20000)
b1.withdraw(7000)
b1.display_balance()
b1.withdraw(400)
b1.display_balance()



class employee():
    def __init__(self,name,emp_id,salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary

    def display_employee(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)

class boss(employee):
    def __init__(self, name, employee_id, salary, department):
        super().__init__(name, employee_id, salary)
        self.department = department
    def display_boss(self):
        self.display_employee()
        print("Department:", self.department)



class CreditCard:
    def payment(self):
        print("Payment is done")
class UPI:
    def payment(self):
        print("Payment is done")

class NetBanking:
    def payment(self):
        print("Payment is done")






class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def start(self):
        print("Car starts")

class Bike(Vehicle):
    def start(self):
        print("Bike starts")

class Bus(Vehicle):
    def start(self):
        print("Bus starts")


class student():
    def __init__(self,name,roll_no,marks): 
        self.name= name
        self.roll_no=roll_no
        self.marks=marks

    def display_details(self):
       print("student Name:", self.name)
       print("Roll Number:", self.roll_no)
       print("Marks:", self.marks)
       print("cudhsujd")

s1 = student("riddhi", 11,65)
s2 = student("shweta",5,90)
s3 = student("rakhi",2,85)

s1.display_details()
s2.display_details()
s3.display_details()


from abc import ABC, abstractmethod
    
class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        area = self.length * self.breadth
        print("Area of Rectangle:", area)



class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = 3.14 * self.radius * self.radius
        print("Area of Circle:", area)


  
  
  
class Book:
    def __init__(self, book_name, author, price):
        self.book_name = book_name
        self.author = author
        self.price = price

    
    def display_book(self):
        print("Book Name:", self.book_name)
        print("Author:", self.author)
        print("Price:", self.price)

    
    def apply_discount(self, discount):
        self.price = self.price - discount
        print("Discount Applied:", discount)
        print("New Price:", self.price)



b1 = Book("engliah", "John", 500)
b2 = Book("The Jungle Book", "Rudyard Kipling", 700)
b3 = Book("Web Development", "David", 400)




class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    def display_doctor(self):
        self.display_person()
        print("Specialization:", self.specialization)


class Surgeon(Doctor):
    def __init__(self, name, age, specialization, experience):
        super().__init__(name, age, specialization)
        self.experience = experience

    def display_surgeon(self):
        self.display_doctor()
        print("Operation Experience:", self.experience, "years")




class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary
    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully")
        else:
            print("Invalid salary")



