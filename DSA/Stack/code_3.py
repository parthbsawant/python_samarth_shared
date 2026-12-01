# Write a function pop(stack).

# Requirements:
# - Check whether the stack is empty.
# - If empty, display "Stack Underflow!".
# - Otherwise, remove and display the top element.

stack = [10, 20, 30, 40, 50]

print(stack)
print(len(stack))

def pop(stack):
    if len(stack) <= 0:
        print("Stack is empty : Stack Underflow!!")
    else:
        stack.pop()


print("-------------------------------------")
pop(stack)
print(stack)
print(len(stack))
print("-------------------------------------")
pop(stack)
print(stack)
print(len(stack))
print("-------------------------------------")
pop(stack)
print(stack)
print(len(stack))
print("-------------------------------------")

