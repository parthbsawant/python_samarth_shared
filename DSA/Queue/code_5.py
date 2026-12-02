# is_empty() --> to check if a queue is empty or not

queue1 = [10, 20, 30, 40, 50]

queue2 = []

def is_empty(queue):
    if len(queue) <= 0:
        print("Queue is Empty!!")
    else:
        print("Queue is not Empty")

is_empty(queue1)
print("---------------")
is_empty(queue2)