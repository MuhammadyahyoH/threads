import threading
import time
# =========================================================
# 1-MASALA
# Funksiya:
# - 1 sekund kutadi
# - joriy thread nomini chiqaradi
#
# threading.current_thread().name ishlatilsin
# =========================================================
# def function():
#     time.sleep(1)
#     name=threading.current_thread().name
#     print(f'{name} is running')
# thread1=threading.Thread(target=function, name="thread1")
# thread1.start()

# =========================================================
# 2-MASALA
# Funksiya:
# - ish boshlagan vaqtini (time.time())
# - thread nomini
#
# konsolga chiqarsin.
#
# Funksiyani 4 ta thread orqali ishga tushiring.
# =========================================================
# import threading
# import time
#
# def function():
#     print("function is working")
#     start = time.time()
#     name = threading.current_thread().name
#     print(f"Name: {name}, time: {start}")
#
# thread1 = threading.Thread(target=function, name="thread1")
# thread2 = threading.Thread(target=function, name="thread2")
# thread3 = threading.Thread(target=function, name="thread3")
# thread4 = threading.Thread(target=function, name="thread4")
# thread5 = threading.Thread(target=function, name="thread5")
#
# thread1.start()
# thread2.start()
# thread3.start()
# thread4.start()
# thread5.start()
# =========================================================
# 3-MASALA
# Funksiya:
# - random sekund (1â€“3) sleep qilsin
# - thread nomini chiqarsin
#
# 5 ta thread bilan ishga tushiring.
# =========================================================
# import random
# random_time=random.randint(0,5)
# def function():
#     time.sleep(random_time)
#     name=threading.current_thread().name
#     print(f'Name: {name}')
#
# thread1 = threading.Thread(target=function, name="thread1")
# thread2 = threading.Thread(target=function, name="thread2")
# thread3 = threading.Thread(target=function, name="thread3")
# thread4 = threading.Thread(target=function, name="thread4")
# thread5 = threading.Thread(target=function, name="thread5")
#
# thread1.start()
# thread2.start()
# thread3.start()
# thread4.start()
# thread5.start()
# =========================================================
# 4-MASALA
# Funksiya:
# - berilgan sonni kvadratini hisoblasin
# - natijani global listga qoâ€˜shsin
#
# 5 ta thread ishlatilsin.
#
# Savol:
# - Bu yerda race condition boâ€˜lishi mumkinmi?
# =========================================================


# =========================================================
# 5-MASALA
# Funksiya:
# - 3 marta ishlasin
# - har safar thread nomi va iteration raqamini chiqarsin
# - har iteration orasida 1 sekund kutib tursin
#
# 2 ta thread bilan ishga tushiring.
# =========================================================
# def function_iteration():
#     for i in range(1,4):
#         name=threading.current_thread().name
#         print(f'Name: {name} iteration:{i}')
#         time.sleep(1)
# thread1 = threading.Thread(target=function_iteration, name="thread1")
# thread2 = threading.Thread(target=function_iteration, name="thread2")
#
# thread1.start()
# thread2.start()
