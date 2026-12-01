# A railway reservation system maintains recently booked tickets using a stack. 
# The latest booking is cancelled first.
# Requirements:
# Push a ticket ID whenever a ticket is booked.
# Display all booked ticket IDs.
# Cancel the most recently booked ticket.
# Display the cancelled ticket ID.
# Search for a particular ticket ID.
# Display the total number of booked tickets.


stack = [1,2,3,4,5,6,7,8,9,10]

ticket_status = "booked"

def push(stack, id):
    stack.append(id)

def pop(stack):
    if len(stack) <= 0:
        print("Stack is empty")
    else:
        return stack.pop()

def peek(stack):
    if len(stack) <= 0:
        print("Stack is empty")
    else:
        return stack[-1]

def display(stack):
    return stack

def search(stack, id):
    if id in stack:
        print("Ticket id found")
    else:
        print("Ticker id not found")

if ticket_status == "booked":
    push(stack, 11)

print("All Booked ticket ID's are : ", display(stack))

print("------------------------------------------------------------")

cancelled_ticket_id = pop(stack)

print("ID of Cancelled ticket : ", cancelled_ticket_id)

print("------------------------------------------------------------")

search(stack, 5)

print("------------------------------------------------------------")

print("Total Number of Booked Tickets : ", len(stack))