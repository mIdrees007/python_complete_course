#MULTITHREADING = Used to perform multiple tasks concurrently(multitasking)
# GOod for I/O bound tasks like reading files or fetching data from APIS
#  threading.thread(target=my_funtion)

import threading
import time
#running in main thread
def walk_dog():
    time.sleep(8)
    print(f"You finish to walking the dog. ")

def take_out_trash():
    time.sleep(2)
    print(f"You take out the trash.")

def get_mail():
    time.sleep(4)
    print(f"You take th email.")

# walk_dog()
# take_out_trash()
# get_mail()

chore1 = threading.Thread(target=walk_dog)
chore1.start()


chore2 = threading.Thread(target=take_out_trash)
chore2.start()

chore3 = threading.Thread(target=get_mail)
chore3.start()
print("_________________________________________________________________")
chore1.join()
chore2.join()
chore3.join()

print(f"All Threads completed.")


print("_________________________________________________________________")


print("________Functions take arguments___________")
def walk_dog1(first, last):
    time.sleep(8)
    print(f"You finish to walking the {first} {last}. ")

def take_out_trash1():
    time.sleep(2)
    print(f"You take out the trash.")

def get_mail1():
    time.sleep(4)
    print(f"You take th email.")

# walk_dog()
# take_out_trash()
# get_mail()

chore1 = threading.Thread(target=walk_dog1, args = ("Scooby", "Dog"))
chore1.start()


chore2 = threading.Thread(target=take_out_trash1)
chore2.start()

chore3 = threading.Thread(target=get_mail1)
chore3.start()
print("_________________________________________________________________")
chore1.join()
chore2.join()
chore3.join()

print(f"All Threads completed.")
print("_________________________________________________________________")
