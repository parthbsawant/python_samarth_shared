# ENQUEUE operation
# Create a function
# Requirements:
# 1. Accept a Queue and an element.
# 2. Insert the element at the REAR.
# 3. Display a success message.
# 4. Display the updated Queue.

# queue = []

# def enqueue(queue, element):
#     queue.append(element)

# enqueue(10)
# print(queue)
# enqueue(20)
# print(queue)
# enqueue(30)
# print(queue)
# enqueue(40)
# print(queue)


queue = []

def push(queue, element):
    queue.append(element)
    
print("-------------------------------")
push(queue, 10)
print(queue)
print("-------------------------------")
push(queue, 20)
print(queue)
print("-------------------------------")
push(queue, 30)
print(queue)
print("-------------------------------")
push(queue, 40)
print(queue)
print("-------------------------------")