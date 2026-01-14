"""
1. Masala

Tasodifiy (random) son qaytaradigan funksiya yozing.
Ushbu funksiyani alohida thread orqali ishga tushiring
va natijani konsolga chiqaring.

Talab:
- threading.Thread ishlatilsin
"""

# import threading
# import random
# import time
#
# def random_number():
#     number = random.randint(1000, 9999)
#     time.sleep(3)
#     print(f'Random number: {number}')
# thread1=threading.Thread(target=random_number)
# thread1.start()



# import threading
#
# def plus(a,b):
#     i=0
#     while i<1000:
#         r=a+b
#         i+=1
#     print("qo'shish bajarildi")
#
# def minus(a,b):
#     i=0
#     while i<1000:
#         r=a-b
#         i+=1
#     print("Ayirish bajarildi")
#
# thread2 = threading.Thread(target=minus,args=(16,9))
# thread2.start()
#
# thread1 = threading.Thread(target=plus,args=(16,9))
# thread1.start()


# import time
# import threading
#
# def name(a:int):
#     time.sleep(1)
#     print(f"number:{a}")
#     start=time.time()
#     print(start)
# thread1 = threading.Thread(target=name, args=(1,))
# thread2 = threading.Thread(target=name, args=(1,))
# thread3 = threading.Thread(target=name, args=(1,))
# thread4 = threading.Thread(target=name, args=(1,))
# thread5 = threading.Thread(target=name, args=(1,))
#
# thread1.start()
# thread2.start()
# thread3.start()
# thread4.start()
# thread5.start()



