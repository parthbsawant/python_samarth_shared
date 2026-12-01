# Write a function peek(stack).

# Requirements:
# - Check whether the stack is empty.
# - If empty, display "Stack is empty!".
# - Otherwise, display the topmost element without removing it.

stack = [10, 20, 30, 40, 50]

def peek(stack):
    if len(stack) <= 0:
        print("Stack is empty : Stack Underflow!!")
    else:
        print(stack[-1])

print("-------------------------------------")
peek(stack)
print(stack)
print(len(stack))
print("-------------------------------------")


