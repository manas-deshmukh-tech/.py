import threading
import time

def calculate_square(numbers):
    for num in numbers:
        print(f"Square of {num} = {num ** 2}")
        time.sleep(1)

def calculate_cube(numbers):
    for num in numbers:
        print(f"Cube of {num} = {num ** 3}")
        time.sleep(1)

numbers = [1, 2, 3, 4, 5]

t1 = threading.Thread(target=calculate_square, args=(numbers,))
t2 = threading.Thread(target=calculate_cube, args=(numbers,))

start = time.time()

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution completed!")
print("Total time:", round(time.time() - start, 2), "seconds")
