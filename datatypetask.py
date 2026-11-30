a=10
b="siddhi"
c=30.9
d= True
e={1,2,3,4}
f=[2,3,4,9]
g=(1,2,4,8)
j=None
i={"name:""siddhi","city:" "pune"}

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(j))
print(type(i))


emp_id = 101
name = "Rahul"
salary = 25000.50
department = "IT"
status = True

print("Employee ID:", emp_id)
print("Employee Name:", name)
print("Salary:", salary)
print("Department:", department)
print("Employment Status:", status)



num ="250"
num =int (num)
square =num**2

print("interger value:",num)
print("square:",square)


num =45
a=float(num)
b=str(num)
c=bool(num)

print("float:",a)
print("string:",b)
print("boolan:",c)

num=99.99
a=int(num)
print("integer:",a)


num=input("enter a number:")
result =int(num)
print("string value:",num)
print("intger value:",result)
print("data type:",type(result))


a = 100
b = 20.5

print(str(a) + str(b))
print(int(b))
print(float(a))
print(bool(0))
print(bool(""))


name = input("enter your full name:")

print("uppercase:",name.upper())
print("lowercase:",name.lower())




name = input("enter a string:")
count = len(name)
print("total characters:", count)


str1="banana"
count=str1.count("a")
print("lettar a appers:",count,"time")


str1 = input ("enter a sentence")
result = str1.replace(" ","-")
print("updated sentence:", result)


name= input("enter your name:")
age=int(input("enter your age:"))
city=input("enter ypur city:")
print("my name is {}, i am {} year old and i live in {}.".format(name,age,city))

numbers=[10,90,80,52,55,44,34,37,88,66,77,50,45,22,23,33]
for i in numbers:
    if i > 50:
        print(i)

numbers=[10,70,98,33,90,23]
numbers.sort()        
print("second largest number:",numbers[-2])


number=[1,2,3,4,5]
number.reverse()
print(number)


numbers = [10, 15, 20, 25, 30, 35, 40]

total = 0

for i in numbers:
    if i % 2 == 0:
        total = total + i

print(" sum of all even numbers:", total)



students = [
    ["Siddhi", 85],
    ["Rahul", 90],
    ["Priya", 78]
]

print("Student 1 Name:", students[0][0])
print("Student 1 Marks:", students[0][1])

print("Student 2 Name:", students[1][0])
print("Student 2 Marks:", students[1][1])

print("Student 3 Name:", students[2][0])
print("Student 3 Marks:", students[2][1])