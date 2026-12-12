# PHASE 3 – SEARCHING AND SORTING OPERATIONS

class TouristDestination:
    def __init__(self, place, city, cost, time, rating):
        self.place = place
        self.city = city
        self.cost = cost
        self.time = time
        self.rating = rating

    def display(self):
        print(f"{self.place} | {self.city} | ₹{self.cost} | {self.time} | Rating: {self.rating}")


# Tourist dataset
destinations = [
    TouristDestination("Goa Beaches", "Goa", 5000, 8, 4.8),
    TouristDestination("Ladakh Mountains", "Ladakh", 12000, 48, 4.9),
    TouristDestination("Mysore Palace", "Mysore", 2500, 3, 4.8),
    TouristDestination("Ooty Lake", "Ooty", 3000, 5, 4.6),
    TouristDestination("New York City", "New York", 75000, 18, 4.9),
    TouristDestination("Swiss Alps", "Zurich", 90000, 16, 5.0)
]

print("TOURIST DESTINATION DATASET")
print("-" * 60)

for d in destinations:
    d.display()
    # LINEAR SEARCH

def linear_search(data, place_name):
    for d in data:
        if d.place.lower() == place_name.lower():
            return d
    return None


print("\nLINEAR SEARCH")
result = linear_search(destinations, "Goa Beaches")

if result:
    result.display()
else:
    print("Destination not found")
    # BINARY SEARCH

# Sort dataset alphabetically first
sorted_places = sorted(destinations, key=lambda x: x.place)


def binary_search(data, target):
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2

        if data[mid].place.lower() == target.lower():
            return data[mid]

        elif target.lower() < data[mid].place.lower():
            high = mid - 1
        else:
            low = mid + 1

    return None


print("\nBINARY SEARCH")
result = binary_search(sorted_places, "Swiss Alps")

if result:
    result.display()
else:
    print("Destination not found")
    # INSERTION SORT BY COST

def insertion_sort(data):
    arr = data.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j].cost > key.cost:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


print("\nINSERTION SORT BY COST")
sorted_cost = insertion_sort(destinations)

for d in sorted_cost:
    d.display()
    # MERGE SORT BY RATING (DESCENDING)

def merge_sort(data):
    if len(data) <= 1:
        return data

    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i].rating > right[j].rating:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


print("\nMERGE SORT BY RATING")
sorted_rating = merge_sort(destinations)

for d in sorted_rating:
    d.display()
    # ITINERARY ANALYSIS WORKFLOW

print("\nITINERARY ANALYSIS (BUDGET ≤ ₹10000)")

budget = 10000

for d in destinations:
    if d.cost <= budget:
        d.display()
        # PRIORITY-BASED RECOMMENDATION USING HEAP

import heapq

heap = []

for d in destinations:
    # Negative rating gives highest rating first
    heapq.heappush(heap, (-d.rating, d.place, d))

print("\nTOP 3 RECOMMENDED DESTINATIONS")

for i in range(3):
    rating, place, d = heapq.heappop(heap)
    d.display()
    # FINAL SUMMARY

print("\n" + "=" * 60)
print("PHASE 3 COMPLETED SUCCESSFULLY")
print("=" * 60)

print("Modules Implemented:")
print("1. Linear Search")
print("2. Binary Search")
print("3. Insertion Sort")
print("4. Merge Sort")
print("5. Itinerary Analysis Workflow")
print("6. Heap / Priority-Based Recommendation")

print("\nObjective Achieved:") 
print("Efficient searching and sorting of tourist destinations based on")
print("cost, travel time, and rating for better itinerary generation.")