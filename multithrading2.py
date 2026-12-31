# import threading
# import time

# def student():
#     for i in range(5):
#         print("Student is studying")
#         time.sleep(1)

# def teacher():
#     for i in range(5):
#         print("Teacher is teaching")
#         time.sleep(1)

# t1 = threading.Thread(target=student)
# t2 = threading.Thread(target=teacher)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("Both tasks completed")


# import threading
# import time

# def student():
#     for i in range(4):
#         print("student read")
#         time.sleep(1)
# def teacher():
#     for i in range(4):
#      print("teacher teaching")
#     time.sleep(1)

# t1 = threading.Thread(target=student)
# t2 =threading.Thread(target=teacher)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("both tasks completed")

# 1. Print numbers using two threads

# import threading

# def even():
#    for i in range(4,11,20):
#       print("even:",i)

# def odd():
#    for i in range(3,7,13):
#       print("odd:",i)


# t1=threading.Thread(target=even)
# t2=threading.Thread(target=odd)

# t1.start()
# t2.start()

# t1.join()
# t2.join()


import threading

def display():
   for i in range(2):
    print("my name is siddhi")

t1=threading.Thread(target=display)
t1.start()
t1.join()