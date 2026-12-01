# Write a function is_empty(stack).

# Requirements:
# - Return True if the stack is empty.
# - Return False otherwise.

stack1 = [10, 20, 30, 40, 50]
stack2 = []

print(stack1)
print(len(stack1))

print(stack2)
print(len(stack2))

def is_empty(stack):
    if len(stack) <= 0:
        print("TRUE")
    else:
        print("FALSE")

is_empty(stack1)
is_empty(stack2)