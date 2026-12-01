# Requirements:
# 1. Initialize an empty stack.
# 2. Create separate functions for:
#    - push()
#    - pop()
#    - peek()
#    - is_empty()
#    - display()
# 3. Create a menu-driven program.
# 4. Allow the user to select an operation.
# 5. Keep displaying the menu until the user chooses Exit.

stack = []

def push(stack, element):
    stack.append(element)

def pop(stack):
    if len(stack) <= 0:
        print("Stack is Empty")
    else:
        stack.pop()

def peek(stack):
    if len(stack) <= 0:
        print("Stack is empty")
    else:
        print(stack[-1])

def is_empty(stack):
    if len(stack) <= 0:
        print("true")
    else:
        print("false")

def display(stack):
    print(stack)

# print("1 = push, 2 = pop, 3 = peek, 4 = is_empty, 5 = display the stack")

# user_input = int(input("Enter your option"))

# if user_input == 1:
#     element = int(input("Enter the element"))
#     push(stack, 10)
# elif user_input == 2:
#     pop(stack)
# elif user_input == 3:
#     peek(stack)
# elif user_input == 4:
#     is_empty(stack)
# elif user_input == 5:
#     display(stack)
# else:
#     print("Invalid Input Entered")