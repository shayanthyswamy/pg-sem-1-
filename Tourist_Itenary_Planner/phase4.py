# ============================================================
# PHASE 4 – ALGORITHMIC PROBLEM SOLVING
# SMART TOURIST ITINERARY PLANNER
# ============================================================

# ------------------------------------------------------------
# 1. TOURIST DESTINATION DATASET
# ------------------------------------------------------------

class TouristDestination:
    def __init__(self, place, cost, travel_time, rating):
        self.place = place
        self.cost = cost
        self.travel_time = travel_time
        self.rating = rating

    def display(self):
        print(
            f"{self.place:<20} | "
            f"₹{self.cost:<8} | "
            f"{self.travel_time:<12} | "
            f"{self.rating}/5"
        )


destinations = [
    TouristDestination("Goa Beaches", 5000, 8, 4.8),
    TouristDestination("Mysore Palace", 2500, 3, 4.6),
    TouristDestination("Ooty Hills", 3500, 5, 4.7),
    TouristDestination("Ladakh Mountains", 12000, 48, 4.9),
    TouristDestination("Swiss Alps", 25000, 16, 4.9),
    TouristDestination("New York City", 30000, 18, 4.7),
    TouristDestination("Coorg Hills", 4000, 6, 4.5),
    TouristDestination("Jaipur Forts", 4500, 4, 4.6),
    TouristDestination("Kerala Backwaters", 6000, 7, 4.8),
    TouristDestination("Manali Valley", 8000, 10, 4.7),
    TouristDestination("Hampi Ruins", 3000, 4, 4.6),
    TouristDestination("Agra Taj Mahal", 3500, 3, 4.8),
    TouristDestination("Darjeeling Hills", 5500, 8, 4.5),
    TouristDestination("Rishikesh River", 4000, 5, 4.6),
    TouristDestination("Andaman Islands", 10000, 12, 4.9)
]


# ------------------------------------------------------------
# 2. DISPLAY DESTINATION DATASET
# ------------------------------------------------------------

def display_dataset():
    print("\n" + "=" * 75)
    print("              TOURIST DESTINATION DATASET")
    print("=" * 75)

    print(
        f"{'Destination':<20} | "
        f"{'Cost':<9} | "
        f"{'Travel Time':<12} | "
        f"Rating"
    )

    print("-" * 75)

    for destination in destinations:
        destination.display()

    print("=" * 75)


# ------------------------------------------------------------
# 3. GREEDY ALGORITHM – BUDGET-BASED SELECTION
# ------------------------------------------------------------

def greedy_budget_selection(budget):
    print("\n" + "=" * 60)
    print("       GREEDY ALGORITHM – BUDGET SELECTION")
    print("=" * 60)

    selected = []
    remaining_budget = budget

    # Prioritize destinations with higher ratings per unit cost.
    sorted_destinations = sorted(
        destinations,
        key=lambda d: (d.rating / d.cost, d.rating),
        reverse=True
    )

    for destination in sorted_destinations:
        if destination.cost <= remaining_budget:
            selected.append(destination)
            remaining_budget -= destination.cost

    if selected:
        print(f"\nAvailable Budget: ₹{budget}")
        print("\nSelected Destinations:")

        total_cost = 0

        for destination in selected:
            print(
                f"- {destination.place} | "
                f"Cost: ₹{destination.cost} | "
                f"Rating: {destination.rating}/5"
            )
            total_cost += destination.cost

        print("-" * 60)
        print(f"Total Cost: ₹{total_cost}")
        print(f"Remaining Budget: ₹{remaining_budget}")
        print(f"Total Destinations: {len(selected)}")
    else:
        print("No destinations fit within the available budget.")

    return selected


# ------------------------------------------------------------
# 4. GREEDY ALGORITHM – TRAVEL-TIME SELECTION
# ------------------------------------------------------------

def greedy_time_selection(max_travel_time):
    print("\n" + "=" * 60)
    print("       GREEDY ALGORITHM – TRAVEL-TIME SELECTION")
    print("=" * 60)

    selected = []
    total_time = 0

    # Prefer highly rated destinations with shorter travel times.
    sorted_destinations = sorted(
        destinations,
        key=lambda d: (d.rating / d.travel_time, d.rating),
        reverse=True
    )

    for destination in sorted_destinations:
        if total_time + destination.travel_time <= max_travel_time:
            selected.append(destination)
            total_time += destination.travel_time

    if selected:
        print(f"\nMaximum Travel Time: {max_travel_time} hours")
        print("\nRecommended Destinations:")

        for destination in selected:
            print(
                f"- {destination.place} | "
                f"Travel Time: {destination.travel_time} hours | "
                f"Rating: {destination.rating}/5"
            )

        print("-" * 60)
        print(f"Total Travel Time: {total_time} hours")
        print(f"Remaining Time: {max_travel_time - total_time} hours")
    else:
        print("No destinations fit within the available travel time.")

    return selected


# ------------------------------------------------------------
# 5. DYNAMIC PROGRAMMING – 0/1 KNAPSACK
# MAXIMIZE DESTINATION RATINGS WITHIN A BUDGET
# ------------------------------------------------------------

def dynamic_programming_optimization(budget):
    print("\n" + "=" * 60)
    print("       DYNAMIC PROGRAMMING – BUDGET OPTIMIZATION")
    print("=" * 60)

    # Budget is converted to units of ₹500 to reduce memory usage.
    unit = 500
    capacity = budget // unit
    n = len(destinations)

    dp = [[0.0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        destination = destinations[i - 1]
        weight = (destination.cost + unit - 1) // unit
        value = destination.rating

        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]

            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    dp[i - 1][w - weight] + value
                )

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] > dp[i - 1][w]:
            destination = destinations[i - 1]
            selected.append(destination)
            w -= (destination.cost + unit - 1) // unit

    selected.reverse()

    if selected:
        total_cost = sum(d.cost for d in selected)
        total_rating = sum(d.rating for d in selected)

        print(f"\nAvailable Budget: ₹{budget}")
        print("\nOptimized Destinations:")

        for destination in selected:
            print(
                f"- {destination.place} | "
                f"Cost: ₹{destination.cost} | "
                f"Rating: {destination.rating}/5"
            )

        print("-" * 60)
        print(f"Total Cost: ₹{total_cost}")
        print(f"Remaining Budget: ₹{budget - total_cost}")
        print(f"Combined Destination Rating: {total_rating:.1f}")
        print(f"Number of Destinations: {len(selected)}")
    else:
        print("No destinations fit within the available budget.")

    return selected


# ------------------------------------------------------------
# 6. BACKTRACKING – GENERATE VALID ITINERARIES
# ------------------------------------------------------------

def backtracking_itinerary(budget, max_destinations):
    print("\n" + "=" * 60)
    print("       BACKTRACKING – ITINERARY GENERATION")
    print("=" * 60)

    valid_itineraries = []
    current_itinerary = []

    def backtrack(index, current_cost, current_rating):
        if current_itinerary:
            valid_itineraries.append(
                (
                    current_cost,
                    current_rating,
                    current_itinerary.copy()
                )
            )

        if index >= len(destinations):
            return

        if len(current_itinerary) >= max_destinations:
            return

        for i in range(index, len(destinations)):
            destination = destinations[i]

            if current_cost + destination.cost <= budget:
                current_itinerary.append(destination)

                backtrack(
                    i + 1,
                    current_cost + destination.cost,
                    current_rating + destination.rating
                )

                current_itinerary.pop()

    backtrack(0, 0, 0)

    if not valid_itineraries:
        print("No valid itinerary found within the given constraints.")
        return []

    # Prefer the highest combined rating, then the lowest total cost.
    valid_itineraries.sort(
        key=lambda item: (-item[1], item[0])
    )

    best_cost, best_rating, best_itinerary = valid_itineraries[0]

    print(f"\nAvailable Budget: ₹{budget}")
    print(f"Maximum Destinations: {max_destinations}")
    print(f"Valid Itineraries Generated: {len(valid_itineraries)}")
    print("\nBest Itinerary:")

    for index, destination in enumerate(best_itinerary, start=1):
        print(
            f"{index}. {destination.place} | "
            f"Cost: ₹{destination.cost} | "
            f"Rating: {destination.rating}/5"
        )

    print("-" * 60)
    print(f"Total Cost: ₹{best_cost}")
    print(f"Remaining Budget: ₹{budget - best_cost}")
    print(f"Combined Destination Rating: {best_rating:.1f}")

    return best_itinerary


# ------------------------------------------------------------
# 7. DATA ANALYSIS
# ------------------------------------------------------------

def analyze_dataset():
    print("\n" + "=" * 60)
    print("              TOURIST DATA ANALYSIS")
    print("=" * 60)

    total_destinations = len(destinations)
    average_cost = sum(d.cost for d in destinations) / total_destinations
    average_time = sum(
        d.travel_time for d in destinations
    ) / total_destinations
    average_rating = sum(
        d.rating for d in destinations
    ) / total_destinations

    cheapest = min(destinations, key=lambda d: d.cost)
    most_expensive = max(destinations, key=lambda d: d.cost)
    highest_rated = max(destinations, key=lambda d: d.rating)
    shortest_trip = min(destinations, key=lambda d: d.travel_time)
    longest_trip = max(destinations, key=lambda d: d.travel_time)

    print(f"\nTotal Destinations: {total_destinations}")
    print(f"Average Cost: ₹{average_cost:.2f}")
    print(f"Average Travel Time: {average_time:.2f} hours")
    print(f"Average Rating: {average_rating:.2f}/5")

    print(f"\nCheapest Destination: {cheapest.place} (₹{cheapest.cost})")
    print(
        f"Most Expensive Destination: "
        f"{most_expensive.place} (₹{most_expensive.cost})"
    )
    print(
        f"Highest-Rated Destination: "
        f"{highest_rated.place} ({highest_rated.rating}/5)"
    )
    print(
        f"Shortest Travel Time: "
        f"{shortest_trip.place} ({shortest_trip.travel_time} hours)"
    )
    print(
        f"Longest Travel Time: "
        f"{longest_trip.place} ({longest_trip.travel_time} hours)"
    )

    print("=" * 60)


# ------------------------------------------------------------
# 8. FINAL RECOMMENDATION
# ------------------------------------------------------------

def final_recommendation(budget, max_travel_time):
    print("\n" + "=" * 60)
    print("              FINAL RECOMMENDATION")
    print("=" * 60)

    eligible = [
        d for d in destinations
        if d.cost <= budget and d.travel_time <= max_travel_time
    ]

    if not eligible:
        print(
            "No single destination satisfies both the budget "
            "and travel-time limits."
        )
        return

    best = max(
        eligible,
        key=lambda d: (d.rating, -d.cost, -d.travel_time)
    )

    print(f"\nRecommended Destination: {best.place}")
    print(f"Estimated Cost: ₹{best.cost}")
    print(f"Travel Time: {best.travel_time} hours")
    print(f"Rating: {best.rating}/5")
    print(f"Remaining Budget: ₹{budget - best.cost}")
    print(
        f"Remaining Travel Time: "
        f"{max_travel_time - best.travel_time} hours"
    )

    print("\nOther Suitable Destinations:")

    for destination in sorted(
        eligible,
        key=lambda d: (-d.rating, d.cost)
    ):
        if destination != best:
            print(
                f"- {destination.place} | "
                f"₹{destination.cost} | "
                f"{destination.travel_time} hours | "
                f"{destination.rating}/5"
            )

    print("=" * 60)


# ------------------------------------------------------------
# 9. MAIN MENU – PHASE 4
# ------------------------------------------------------------

def phase4_menu():
    while True:
        print("\n")
        print("=" * 60)
        print("       SMART TOURIST ITINERARY PLANNER")
        print("             PHASE 4 MENU")
        print("=" * 60)
        print("1. Display Tourist Dataset")
        print("2. Greedy Budget-Based Selection")
        print("3. Greedy Travel-Time Selection")
        print("4. Dynamic Programming Optimization")
        print("5. Backtracking Itinerary Generation")
        print("6. Tourist Data Analysis")
        print("7. Final Destination Recommendation")
        print("8. Run Complete Phase 4 Workflow")
        print("9. Exit")
        print("=" * 60)

        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            display_dataset()

        elif choice == "2":
            try:
                budget = int(input("Enter your budget (₹): "))

                if budget < 0:
                    print("Budget cannot be negative.")
                else:
                    greedy_budget_selection(budget)

            except ValueError:
                print("Please enter a valid whole-number budget.")

        elif choice == "3":
            try:
                max_time = int(
                    input("Enter maximum travel time in hours: ")
                )

                if max_time < 0:
                    print("Travel time cannot be negative.")
                else:
                    greedy_time_selection(max_time)

            except ValueError:
                print("Please enter a valid whole-number travel time.")

        elif choice == "4":
            try:
                budget = int(input("Enter your budget (₹): "))

                if budget < 0:
                    print("Budget cannot be negative.")
                else:
                    dynamic_programming_optimization(budget)

            except ValueError:
                print("Please enter a valid whole-number budget.")

        elif choice == "5":
            try:
                budget = int(input("Enter your budget (₹): "))
                max_destinations = int(
                    input("Enter maximum number of destinations: ")
                )

                if budget < 0:
                    print("Budget cannot be negative.")
                elif not 1 <= max_destinations <= len(destinations):
                    print(
                        f"Enter a number between 1 and "
                        f"{len(destinations)}."
                    )
                else:
                    backtracking_itinerary(
                        budget,
                        max_destinations
                    )

            except ValueError:
                print("Please enter valid whole numbers.")

        elif choice == "6":
            analyze_dataset()

        elif choice == "7":
            try:
                budget = int(input("Enter your budget (₹): "))
                max_time = int(
                    input("Enter maximum travel time in hours: ")
                )

                if budget < 0 or max_time < 0:
                    print("Budget and travel time cannot be negative.")
                else:
                    final_recommendation(budget, max_time)

            except ValueError:
                print("Please enter valid whole numbers.")

        elif choice == "8":
            try:
                budget = int(input("Enter your budget (₹): "))
                max_time = int(
                    input("Enter maximum travel time in hours: ")
                )
                max_destinations = int(
                    input("Enter maximum number of destinations: ")
                )

                if budget < 0 or max_time < 0:
                    print("Budget and travel time cannot be negative.")
                elif not 1 <= max_destinations <= len(destinations):
                    print(
                        f"Maximum destinations must be between 1 and "
                        f"{len(destinations)}."
                    )
                else:
                    display_dataset()
                    analyze_dataset()
                    greedy_budget_selection(budget)
                    greedy_time_selection(max_time)
                    dynamic_programming_optimization(budget)
                    backtracking_itinerary(
                        budget,
                        max_destinations
                    )
                    final_recommendation(budget, max_time)

                    print("\nPHASE 4 WORKFLOW COMPLETED SUCCESSFULLY.")

            except ValueError:
                print("Please enter valid whole numbers.")

        elif choice == "9":
            print("Exiting Phase 4. Thank you!")
            break

        else:
            print("Invalid choice. Please select an option from 1 to 9.")


# ------------------------------------------------------------
# 10. PROGRAM EXECUTION
# ------------------------------------------------------------

if __name__ == "__main__":
    phase4_menu()