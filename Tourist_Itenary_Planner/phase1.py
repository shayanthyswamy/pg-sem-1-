# ============================================================
# TOURIST ITINERARY PLANNER
# Data Structures and Algorithms Implementation
# ============================================================


# ============================================================
# 1. SINGLY LINKED LIST
# ============================================================

# Tourist destination node
class Destination:
    def __init__(self, place, city, cost, time, rating, category):
        self.place = place
        self.city = city
        self.cost = cost
        self.time = time
        self.rating = rating
        self.category = category
        self.next = None


# Linked List for storing destinations
class DestinationList:
    def __init__(self):
        self.head = None

    def add_destination(self, place, city, cost, time, rating, category):
        new_node = Destination(
            place, city, cost, time, rating, category
        )

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    def display_destinations(self):
        temp = self.head

        if temp is None:
            print("No destinations available")
            return

        print("\n" + "=" * 60)
        print("TOURIST DESTINATIONS")
        print("=" * 60)

        while temp:
            print(f"Place      : {temp.place}")
            print(f"City       : {temp.city}")
            print(f"Cost       : ₹{temp.cost}")
            print(f"TravelTime : {temp.time}")
            print(f"Rating     : {temp.rating}")
            print(f"Category   : {temp.category}")
            print("-" * 60)

            temp = temp.next


# Create linked list object
destinations = DestinationList()


# ============================================================
# 2. ADD TOURIST DESTINATIONS
# ============================================================

destinations.add_destination(
    "Mysore Palace", "Mysore", 2500, "3 hrs", 4.8, "Historical"
)

destinations.add_destination(
    "Coorg Hills", "Coorg", 4000, "6 hrs", 4.7, "Nature"
)

destinations.add_destination(
    "Hampi Ruins", "Hampi", 3500, "7 hrs", 4.9, "Historical"
)

destinations.add_destination(
    "Goa Beaches", "Goa", 5000, "8 hrs", 4.8, "Beach"
)

destinations.add_destination(
    "Ladakh Mountains", "Ladakh", 12000, "2 days", 4.9, "Adventure"
)

destinations.add_destination(
    "Manali Valley", "Manali", 7000, "10 hrs", 4.7, "Nature"
)

destinations.add_destination(
    "Ooty Lake", "Ooty", 3000, "5 hrs", 4.6, "Nature"
)

destinations.add_destination(
    "Jaipur Fort", "Jaipur", 4500, "9 hrs", 4.7, "Historical"
)

destinations.add_destination(
    "Kashmir Valley", "Srinagar", 10000, "1 day", 4.9, "Nature"
)

destinations.add_destination(
    "Andaman Islands", "Port Blair", 15000, "2 days", 4.8, "Beach"
)

destinations.add_destination(
    "New York City", "New York", 75000, "18 hrs", 4.9, "City"
)

destinations.add_destination(
    "Paris Eiffel Tower", "Paris", 68000, "14 hrs", 4.8, "International"
)

destinations.add_destination(
    "Dubai Downtown", "Dubai", 35000, "4 hrs", 4.8, "Luxury"
)

destinations.add_destination(
    "Bali Beach Resort", "Bali", 28000, "7 hrs", 4.9, "Beach"
)

destinations.add_destination(
    "Swiss Alps", "Zurich", 90000, "16 hrs", 5.0, "Nature"
)


# Display all destinations
destinations.display_destinations()


# ============================================================
# 3. STACK IMPLEMENTATION
# ============================================================

# Stack follows LIFO:
# Last In, First Out

# Used for recent itinerary operations

class ItineraryStack:
    def __init__(self):
        self.stack = []

    # Push - add destination
    def push(self, destination):
        self.stack.append(destination)
        print(f"Added to itinerary: {destination}")

    # Pop - remove last selected destination
    def pop(self):
        if len(self.stack) == 0:
            print("Itinerary is empty")
            return None

        removed = self.stack.pop()

        print(f"Removed from itinerary: {removed}")

        return removed

    # Peek - view last selected destination
    def peek(self):
        if len(self.stack) == 0:
            return None

        return self.stack[-1]

    # Display stack
    def display(self):
        print("\n" + "=" * 60)
        print("CURRENT ITINERARY STACK")
        print("=" * 60)

        if len(self.stack) == 0:
            print("Empty")

        else:
            for item in reversed(self.stack):
                print(item)


# Create stack object
itinerary = ItineraryStack()


# Add destinations to itinerary
itinerary.push("Goa Beaches")
itinerary.push("Ladakh Mountains")
itinerary.push("New York City")
itinerary.push("Swiss Alps")


# Display itinerary
itinerary.display()


# Show last selected destination
print("\nLast Selected Destination:", itinerary.peek())


# Remove last selected destination
itinerary.pop()


# Display updated itinerary
itinerary.display()


# ============================================================
# 4. QUEUE IMPLEMENTATION
# ============================================================

# Queue follows FIFO:
# First In, First Out

from collections import deque


class TravelQueue:
    def __init__(self):
        self.queue = deque()

    # Enqueue - add travel request
    def enqueue(self, request):
        self.queue.append(request)

        print(f"Travel request added: {request}")

    # Dequeue - process oldest request
    def dequeue(self):
        if len(self.queue) == 0:
            print("No travel requests available")
            return None

        request = self.queue.popleft()

        print(f"Processing request: {request}")

        return request

    # Display queue
    def display(self):
        print("\n" + "=" * 60)
        print("PENDING TRAVEL REQUESTS")
        print("=" * 60)

        if len(self.queue) == 0:
            print("No pending requests")

        else:
            for item in self.queue:
                print(item)


# Create queue object
travel_requests = TravelQueue()


# Add travel requests
travel_requests.enqueue("Request 1 - Goa Vacation")
travel_requests.enqueue("Request 2 - Ladakh Adventure Trip")
travel_requests.enqueue("Request 3 - New York City Tour")
travel_requests.enqueue("Request 4 - Swiss Alps Tour")


# Display all requests
travel_requests.display()


# Process one request
travel_requests.dequeue()


# Display remaining requests
travel_requests.display()


# ============================================================
# 5. ITERATIVE VS RECURSIVE
# ============================================================


# -------------------------
# Iterative approach
# -------------------------

def count_iterative(destination_list):

    count = 0

    temp = destination_list.head

    while temp:
        count += 1
        temp = temp.next

    return count


# -------------------------
# Recursive approach
# -------------------------

def count_recursive(node):

    # Base condition
    if node is None:
        return 0

    # Recursive call
    return 1 + count_recursive(node.next)


# Compare both approaches
print("\n" + "=" * 60)
print("ITERATIVE VS RECURSIVE COMPARISON")
print("=" * 60)


iter_count = count_iterative(destinations)

rec_count = count_recursive(destinations.head)


print(f"Iterative Count : {iter_count}")

print(f"Recursive Count : {rec_count}")


print("\nOBSERVATION")

print(
    "Iterative approach uses loops and generally consumes less memory."
)

print(
    "Recursive approach uses function calls and additional call-stack memory."
)


# ============================================================
# 6. RATING CALCULATION
# ============================================================


def calculate_average_rating(destination_list):

    temp = destination_list.head

    total_rating = 0

    count = 0

    while temp:

        total_rating += temp.rating

        count += 1

        temp = temp.next

    if count == 0:
        print("No destinations available")
        return

    average_rating = total_rating / count

    print("\n" + "=" * 60)
    print("RATING CALCULATION")
    print("=" * 60)

    print(
        f"Average Destination Rating : {average_rating:.2f}"
    )


calculate_average_rating(destinations)


# ============================================================
# 7. INFIX TO POSTFIX CONVERSION
# ============================================================

# Infix:
#
# TravelCost + HotelCost * Days
#
# Postfix:
#
# TravelCost HotelCost Days * +
#
# The conversion uses a STACK.


class ExpressionStack:

    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):

        if len(self.stack) == 0:
            return None

        return self.stack.pop()

    def peek(self):

        if len(self.stack) == 0:
            return None

        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0


# Operator priority
def precedence(operator):

    if operator == "+" or operator == "-":
        return 1

    if operator == "*" or operator == "/":
        return 2

    return 0


# Check whether character is an operator
def is_operator(character):

    return character in "+-*/"


# Convert infix expression to postfix
def infix_to_postfix(expression):

    stack = ExpressionStack()

    postfix = []

    # Split expression into tokens
    tokens = expression.split()

    for token in tokens:

        # If token is an operand
        if not is_operator(token) and token not in "()":

            postfix.append(token)

        # Opening bracket
        elif token == "(":

            stack.push(token)

        # Closing bracket
        elif token == ")":

            while (
                not stack.is_empty()
                and stack.peek() != "("
            ):

                postfix.append(stack.pop())

            if not stack.is_empty():
                stack.pop()

        # Operator
        elif is_operator(token):

            while (
                not stack.is_empty()
                and stack.peek() != "("
                and precedence(stack.peek())
                >= precedence(token)
            ):

                postfix.append(stack.pop())

            stack.push(token)

    # Empty remaining operators
    while not stack.is_empty():

        postfix.append(stack.pop())

    return " ".join(postfix)


# ============================================================
# 8. POSTFIX EVALUATION
# ============================================================


def postfix_evaluation(postfix_expression, values):

    stack = ExpressionStack()

    tokens = postfix_expression.split()

    for token in tokens:

        # If token is an operator
        if is_operator(token):

            right = stack.pop()

            left = stack.pop()

            if token == "+":

                result = left + right

            elif token == "-":

                result = left - right

            elif token == "*":

                result = left * right

            elif token == "/":

                result = left / right

            stack.push(result)

        else:

            # Get numerical value of variable
            if token in values:

                stack.push(values[token])

            else:

                stack.push(float(token))

    return stack.pop()


# ============================================================
# 9. TOURIST COST CALCULATION USING INFIX AND POSTFIX
# ============================================================

# Example:
#
# Travel Cost = ₹5000
# Hotel Cost per Day = ₹2000
# Number of Days = 3
#
# Infix:
#
# TravelCost + HotelCost * Days
#
# Postfix:
#
# TravelCost HotelCost Days * +
#
# Result:
#
# 5000 + (2000 * 3)
# = ₹11000


travel_cost = 5000

hotel_cost_per_day = 2000

number_of_days = 3


# Infix expression
infix_expression = "TravelCost + HotelCost * Days"


# Convert to postfix
postfix_expression = infix_to_postfix(infix_expression)


# Store values
values = {
    "TravelCost": travel_cost,
    "HotelCost": hotel_cost_per_day,
    "Days": number_of_days
}


# Evaluate postfix expression
total_cost = postfix_evaluation(
    postfix_expression,
    values
)


print("\n" + "=" * 60)
print("INFIX AND POSTFIX EXPRESSION")
print("=" * 60)


print(f"Infix Expression   : {infix_expression}")

print(f"Postfix Expression : {postfix_expression}")


print("\nCOST VALUES")
print("-" * 60)

print(f"Travel Cost        : ₹{travel_cost}")

print(
    f"Hotel Cost / Day   : ₹{hotel_cost_per_day}"
)

print(f"Number of Days     : {number_of_days}")


print("\nTOTAL COST")

print(f"₹{total_cost:.2f}")


# ============================================================
# 10. INFIX / POSTFIX EXPLANATION
# ============================================================


print("\n" + "=" * 60)
print("EXPRESSION PROCESS")
print("=" * 60)


print("Step 1 : Start with the infix expression.")

print(
    "Step 2 : Operators are stored temporarily in a stack."
)

print(
    "Step 3 : Operators are arranged according to precedence."
)

print(
    "Step 4 : The infix expression is converted into postfix."
)

print(
    "Step 5 : The postfix expression is evaluated using a stack."
)

print(
    "Step 6 : The final tourist cost is calculated."
)


# ============================================================
# 11. STACK SIZE CALCULATION
# ============================================================


print("\n" + "=" * 60)
print("STACK CALCULATION")
print("=" * 60)

print(
    f"Selected Destinations in Stack : {len(itinerary.stack)}"
)


# ============================================================
# 12. QUEUE SIZE CALCULATION
# ============================================================


print("\n" + "=" * 60)
print("QUEUE CALCULATION")
print("=" * 60)

print(
    f"Pending Travel Requests : {len(travel_requests.queue)}"
)


# ============================================================
# 13. FINAL PROJECT SUMMARY
# ============================================================


print("\n" + "=" * 60)
print("PROJECT DATA STRUCTURE SUMMARY")
print("=" * 60)

print("1. Singly Linked List  - Stores tourist destinations")

print("2. Stack (LIFO)        - Manages recent itinerary selections")

print("3. Queue (FIFO)        - Manages travel requests")

print("4. Iteration           - Counts destinations using loops")

print("5. Recursion           - Counts destinations recursively")

print("6. Infix/Postfix       - Performs tourist cost calculation")

print("7. Stack Evaluation    - Evaluates postfix expression")

print("8. Calculation         - Finds average rating and sizes")

print("\nTourist Itinerary Planner execution completed.")