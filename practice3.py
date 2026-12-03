num = int(input("enter a number:"))
count = 0 
for i in range (1 ,num +1):
   if num % i == 0:
    count += 1
if count == 2:
 print ("prime number")
else:
  print("not prim number")


a = int(input("ente first number"))
b = int(input("enter second number"))
c = int(input("enter third number"))
if a>b:
  if a<c:
    print (a,"is largest")
else:
  if b>c:
   print(b,"is largest")
  else:
   print(c,"is largest")


num = int(input("enter a number:"))
temp =num
rev = 0
while num >0:
  digit = num %10
  rev =rev *10 +digit
  num = num // 10
  if temp== rev:
    print ("palindrome number")
  else:
   print("not palindrome")


   num = int(input("Enter number: "))

temp = num
total = 0
power = len(str(num))

for i in str(num):
    digit = int(i)
    total = total + digit ** power

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")
num = int(input("Enter number: "))

n = int(input("Enter terms: "))
a = 1
b = 2

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c

a =[1,2,56,78,98] 

largest = a[0]
for i in a:
    if i> largest:
        largest =i
print("largest element:", largest)   


a=[10,20,78,94,48]

largest =a[0]
second = a[0]

for i in a:
    if i>largest:
        second = largest
        largest =i
    elif i> second and i !=largest:
        second = i
print("second largest:", second)


a =[1,2,2,3,4,4,5,5,6,7,7]
new_list =[]
for i in a:
    if i not in new_list:
        new_list.append(i)
print(new_list)


a = [10,20,39,44,84,34]
even =[]
odd =[]

for i in a:
    if i % 2==0:
     even.append(i)
else:
    odd.append(i)
print("even numbers:",even)
print(" odd numbers:",odd)


s = [1,2,5,6]
n = 6
for i in range(1,n+1):
   if i not in a:
      print("missing number:",i)


a = [10,40,1,6,8,34,0] 
largest =a[0]
smallest= a[0]
for i in a :
   if i> largest:
      largest =i
      if i < smallest:
         smallest =i
print("largest:", largest)
print("smallest:",smallest)


a=(1, 2, 4, 3, 4, 2, 2)
num = 2
count = 0
for i in a:
   if i == num:
      count = count + 1
print("count:", count)


a =[1,2,4]
b =[4,5,6]

insersection_set = a. insersection(b)
print (inserasection_set)

insersection_set a& b
print(insersection_set)