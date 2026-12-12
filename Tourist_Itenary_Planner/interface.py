import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import math


# ============================================================
# DESTINATION DATA
# ============================================================

destinations = [
    ("Goa Beaches", "Goa", 5000, "8 hrs", 4.8, "Beach"),
    ("Mysore Palace", "Mysore", 2500, "3 hrs", 4.8, "Historical"),
    ("Ooty Lake", "Ooty", 3000, "5 hrs", 4.6, "Nature"),
    ("Ladakh Mountains", "Ladakh", 12000, "2 days", 4.9, "Adventure"),
    ("Swiss Alps", "Zurich", 90000, "16 hrs", 5.0, "Adventure"),
    ("New York City", "New York", 75000, "18 hrs", 4.9, "City")
]


# ============================================================
# DESTINATION INFORMATION
# ============================================================

destination_info = {}

for place, city, cost, time, rating, category in destinations:
    destination_info[city] = {
        "place": place,
        "cost": cost,
        "time": time,
        "rating": rating,
        "category": category
    }


cities = [x[1] for x in destinations]


# ============================================================
# GRAPH
# ============================================================

graph = {
    "Goa": {
        "Mysore": 3,
        "Ooty": 5
    },

    "Mysore": {
        "Goa": 3,
        "Ooty": 5,
        "Ladakh": 48
    },

    "Ooty": {
        "Goa": 5,
        "Mysore": 5,
        "Ladakh": 48
    },

    "Ladakh": {
        "Mysore": 48,
        "Ooty": 48,
        "Zurich": 16
    },

    "Zurich": {
        "Ladakh": 16,
        "New York": 18
    },

    "New York": {
        "Zurich": 18
    }
}


# ============================================================
# BFS
# ============================================================

def bfs(start, graph_data=None):

    if graph_data is None:
        graph_data = graph

    visited = set()
    queue = deque([start])
    order = []

    while queue:

        node = queue.popleft()

        if node not in visited:

            visited.add(node)
            order.append(node)

            for neighbour in graph_data.get(node, {}):

                if neighbour not in visited:
                    queue.append(neighbour)

    return order


# ============================================================
# DFS
# ============================================================

def dfs(start, graph_data=None):

    if graph_data is None:
        graph_data = graph

    visited = set()
    order = []

    def dfs_recursive(node):

        if node in visited:
            return

        visited.add(node)
        order.append(node)

        for neighbour in graph_data.get(node, {}):

            if neighbour not in visited:
                dfs_recursive(neighbour)

    dfs_recursive(start)

    return order


# ============================================================
# SHORTEST PATH - DIJKSTRA
# ============================================================

def shortest_path(start, end, graph_data=None):

    if graph_data is None:
        graph_data = graph

    distances = {
        node: math.inf
        for node in graph_data
    }

    previous = {
        node: None
        for node in graph_data
    }

    distances[start] = 0

    unvisited = set(graph_data.keys())

    while unvisited:

        current = min(
            unvisited,
            key=lambda node: distances[node]
        )

        if distances[current] == math.inf:
            break

        unvisited.remove(current)

        if current == end:
            break

        for neighbour, weight in graph_data.get(current, {}).items():

            new_distance = distances[current] + weight

            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance
                previous[neighbour] = current

    if distances[end] == math.inf:
        return [], math.inf

    path = []
    current = end

    while current is not None:

        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[end]


# ============================================================
# LONGEST PATH
# ============================================================

def longest_path(start, end, graph_data=None):

    if graph_data is None:
        graph_data = graph

    longest = []
    longest_distance = -1

    def explore(node, visited, path, distance):

        nonlocal longest
        nonlocal longest_distance

        if node == end:

            if distance > longest_distance:

                longest_distance = distance
                longest = path.copy()

            return

        for neighbour, weight in graph_data.get(node, {}).items():

            if neighbour not in visited:

                visited.add(neighbour)
                path.append(neighbour)

                explore(
                    neighbour,
                    visited,
                    path,
                    distance + weight
                )

                path.pop()
                visited.remove(neighbour)

    explore(start, {start}, [start], 0)

    return longest, longest_distance


# ============================================================
# CREATE DYNAMIC GRAPH
# ============================================================

def create_dynamic_graph(entry, destination):

    dynamic_graph = {}

    # Start with all cities
    for city in cities:
        dynamic_graph[city] = {}

    # Copy original connections
    for city in graph:

        for neighbour, weight in graph[city].items():

            dynamic_graph[city][neighbour] = weight

    # Make sure entry and destination exist
    if entry not in dynamic_graph:
        dynamic_graph[entry] = {}

    if destination not in dynamic_graph:
        dynamic_graph[destination] = {}

    # Shortest path
    shortest, shortest_distance = shortest_path(
        entry,
        destination,
        dynamic_graph
    )

    # Longest path
    longest, longest_distance = longest_path(
        entry,
        destination,
        dynamic_graph
    )

    return (
        dynamic_graph,
        shortest,
        shortest_distance,
        longest,
        longest_distance
    )


# ============================================================
# GRAPH LEVELS
# ============================================================

def get_levels(entry, dynamic_graph):

    levels = {
        entry: 0
    }

    queue = deque([entry])

    while queue:

        current = queue.popleft()

        for neighbour in dynamic_graph.get(current, {}):

            if neighbour not in levels:

                levels[neighbour] = levels[current] + 1
                queue.append(neighbour)

    return levels


# ============================================================
# BST
# ============================================================

class BSTNode:

    def __init__(self, city, cost):

        self.city = city
        self.cost = cost

        self.left = None
        self.right = None


def bst_insert(root, city, cost):

    if root is None:
        return BSTNode(city, cost)

    if cost < root.cost:

        root.left = bst_insert(
            root.left,
            city,
            cost
        )

    else:

        root.right = bst_insert(
            root.right,
            city,
            cost
        )

    return root


def create_bst(entry):

    dynamic_graph, _, _, _, _ = create_dynamic_graph(
        entry,
        destination_combo.get()
    )

    root = None

    for city in dynamic_graph:

        cost = destination_info[city]["cost"]

        root = bst_insert(
            root,
            city,
            cost
        )

    return root


# ============================================================
# DRAW BST
# ============================================================

def draw_bst(canvas, root, x, y, dx, level=0):

    if root is None:
        return

    # Draw left branch
    if root.left:

        canvas.create_line(
            x,
            y,
            x - dx,
            y + 80,
            fill="#555555",
            width=2
        )

    # Draw right branch
    if root.right:

        canvas.create_line(
            x,
            y,
            x + dx,
            y + 80,
            fill="#555555",
            width=2
        )

    # Draw node
    canvas.create_oval(
        x - 45,
        y - 25,
        x + 45,
        y + 25,
        fill="#CE93D8",
        outline="#6A1B9A",
        width=3
    )

    canvas.create_text(
        x,
        y - 7,
        text=root.city,
        font=("Arial", 9, "bold")
    )

    canvas.create_text(
        x,
        y + 10,
        text="₹" + str(root.cost),
        font=("Arial", 8)
    )

    draw_bst(
        canvas,
        root.left,
        x - dx,
        y + 80,
        max(dx // 2, 50),
        level + 1
    )

    draw_bst(
        canvas,
        root.right,
        x + dx,
        y + 80,
        max(dx // 2, 50),
        level + 1
    )


# ============================================================
# SHOW BST
# ============================================================

def show_bst():

    entry = entry_combo.get()

    if not entry:
        messagebox.showwarning(
            "Input Required",
            "Please select an entry city."
        )
        return

    window = tk.Toplevel(root_window)

    window.title("Binary Search Tree")
    window.geometry("1100x700")

    title = tk.Label(
        window,
        text="BINARY SEARCH TREE",
        font=("Arial", 22, "bold"),
        bg="#7B1FA2",
        fg="white",
        pady=15
    )

    title.pack(fill="x")

    info = tk.Label(
        window,
        text="BST constructed using destination cost",
        font=("Arial", 12),
        fg="#555555"
    )

    info.pack(pady=10)

    canvas = tk.Canvas(
        window,
        bg="#F8F5FF",
        width=1050,
        height=570
    )

    canvas.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    root = create_bst(entry)

    draw_bst(
        canvas,
        root,
        525,
        70,
        260
    )


# ============================================================
# SHOW BFS
# ============================================================

def show_bfs():

    entry = entry_combo.get()
    destination = destination_combo.get()

    if not entry:
        messagebox.showwarning(
            "Input Required",
            "Please select an entry city."
        )
        return

    dynamic_graph, shortest, shortest_distance, longest, longest_distance = \
        create_dynamic_graph(
            entry,
            destination
        )

    order = bfs(
        entry,
        dynamic_graph
    )

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        "BREADTH FIRST SEARCH (BFS)\n",
        "title"
    )

    output_text.insert(
        tk.END,
        "\nStarting City: " + entry
    )

    output_text.insert(
        tk.END,
        "\n\nTraversal Order:\n"
    )

    for i, city in enumerate(order, 1):

        output_text.insert(
            tk.END,
            f"{i}. {city}\n"
        )


# ============================================================
# SHOW DFS
# ============================================================

def show_dfs():

    entry = entry_combo.get()

    if not entry:
        messagebox.showwarning(
            "Input Required",
            "Please select an entry city."
        )
        return

    dynamic_graph, _, _, _, _ = create_dynamic_graph(
        entry,
        destination_combo.get()
    )

    order = dfs(
        entry,
        dynamic_graph
    )

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        "DEPTH FIRST SEARCH (DFS)\n",
        "title"
    )

    output_text.insert(
        tk.END,
        "\nStarting City: " + entry
    )

    output_text.insert(
        tk.END,
        "\n\nTraversal Order:\n"
    )

    for i, city in enumerate(order, 1):

        output_text.insert(
            tk.END,
            f"{i}. {city}\n"
        )


# ============================================================
# SHOW DESTINATIONS
# ============================================================

def show_destinations():

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        "ALL TOURIST DESTINATIONS\n",
        "title"
    )

    output_text.insert(
        tk.END,
        "\n" + "=" * 75 + "\n"
    )

    for i, item in enumerate(destinations, 1):

        place, city, cost, time, rating, category = item

        output_text.insert(
            tk.END,
            f"\n{i}. {place}\n"
        )

        output_text.insert(
            tk.END,
            f"   City      : {city}\n"
        )

        output_text.insert(
            tk.END,
            f"   Cost      : ₹{cost:,}\n"
        )

        output_text.insert(
            tk.END,
            f"   Time      : {time}\n"
        )

        output_text.insert(
            tk.END,
            f"   Rating    : {rating}/5\n"
        )

        output_text.insert(
            tk.END,
            f"   Category  : {category}\n"
        )


# ============================================================
# TOP RECOMMENDATIONS
# ============================================================

def show_recommendations():

    sorted_data = sorted(
        destinations,
        key=lambda x: x[4],
        reverse=True
    )

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        "TOP TOURIST RECOMMENDATIONS\n",
        "title"
    )

    output_text.insert(
        tk.END,
        "\nBased on destination rating\n\n"
    )

    for i, item in enumerate(sorted_data[:5], 1):

        place, city, cost, time, rating, category = item

        output_text.insert(
            tk.END,
            f"{i}. {place} ({city})\n"
        )

        output_text.insert(
            tk.END,
            f"   Rating: {rating}/5 | "
            f"Cost: ₹{cost:,} | "
            f"Category: {category}\n\n"
        )


# ============================================================
# DRAW GRAPH
# ============================================================

def draw_graph(canvas, dynamic_graph, levels, shortest_path_data,
               longest_path_data):

    canvas.delete("all")

    positions = {}

    level_nodes = {}

    for city, level in levels.items():

        if level not in level_nodes:
            level_nodes[level] = []

        level_nodes[level].append(city)

    canvas_width = 1100

    for level, nodes in level_nodes.items():

        count = len(nodes)

        spacing = canvas_width / (count + 1)

        for i, city in enumerate(nodes):

            x = spacing * (i + 1)
            y = 100 + level * 120

            positions[city] = (x, y)

    # Draw normal edges
    drawn_edges = set()

    for city in dynamic_graph:

        for neighbour, weight in dynamic_graph[city].items():

            edge = tuple(
                sorted([city, neighbour])
            )

            if edge in drawn_edges:
                continue

            drawn_edges.add(edge)

            if city not in positions or neighbour not in positions:
                continue

            x1, y1 = positions[city]
            x2, y2 = positions[neighbour]

            canvas.create_line(
                x1,
                y1,
                x2,
                y2,
                fill="#AAAAAA",
                width=2
            )

            canvas.create_text(
                (x1 + x2) / 2,
                (y1 + y2) / 2 - 10,
                text=str(weight),
                fill="#555555",
                font=("Arial", 9, "bold")
            )

    # Shortest path edges
    for i in range(len(shortest_path_data) - 1):

        city1 = shortest_path_data[i]
        city2 = shortest_path_data[i + 1]

        if city1 not in positions or city2 not in positions:
            continue

        x1, y1 = positions[city1]
        x2, y2 = positions[city2]

        canvas.create_line(
            x1,
            y1,
            x2,
            y2,
            fill="#2196F3",
            width=6
        )

    # Longest path edges
    for i in range(len(longest_path_data) - 1):

        city1 = longest_path_data[i]
        city2 = longest_path_data[i + 1]

        if city1 not in positions or city2 not in positions:
            continue

        x1, y1 = positions[city1]
        x2, y2 = positions[city2]

        canvas.create_line(
            x1,
            y1,
            x2,
            y2,
            fill="#E91E63",
            width=4
        )

    # Draw nodes
    for city, (x, y) in positions.items():

        canvas.create_oval(
            x - 50,
            y - 30,
            x + 50,
            y + 30,
            fill="#BBDEFB",
            outline="#1976D2",
            width=3
        )

        canvas.create_text(
            x,
            y,
            text=city,
            font=("Arial", 10, "bold")
        )


# ============================================================
# CREATE GRAPH WINDOW
# ============================================================

def create_graph_window(entry, destination):

    dynamic_graph, shortest, shortest_distance, longest, longest_distance = \
        create_dynamic_graph(
            entry,
            destination
        )

    levels = get_levels(
        entry,
        dynamic_graph
    )

    window = tk.Toplevel(root_window)

    window.title("Dynamic Tourist Graph")
    window.geometry("1200x750")

    title = tk.Label(
        window,
        text="DYNAMIC TOURIST DESTINATION GRAPH",
        font=("Arial", 20, "bold"),
        bg="#1976D2",
        fg="white",
        pady=15
    )

    title.pack(fill="x")

    info_frame = tk.Frame(
        window,
        bg="#E3F2FD"
    )

    info_frame.pack(
        fill="x",
        padx=15,
        pady=10
    )

    tk.Label(
        info_frame,
        text=f"Entry: {entry}",
        font=("Arial", 11, "bold"),
        bg="#E3F2FD"
    ).pack(
        side="left",
        padx=20
    )

    tk.Label(
        info_frame,
        text=f"Destination: {destination}",
        font=("Arial", 11, "bold"),
        bg="#E3F2FD"
    ).pack(
        side="left",
        padx=20
    )

    tk.Label(
        info_frame,
        text=f"Shortest Distance: {shortest_distance}",
        font=("Arial", 11, "bold"),
        fg="#1976D2",
        bg="#E3F2FD"
    ).pack(
        side="left",
        padx=20
    )

    canvas = tk.Canvas(
        window,
        bg="white"
    )

    canvas.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    draw_graph(
        canvas,
        dynamic_graph,
        levels,
        shortest,
        longest
    )

    legend = tk.Label(
        window,
        text="Blue = Shortest Path     Pink = Longest Path     Grey = Normal Connection",
        font=("Arial", 10, "bold"),
        pady=8
    )

    legend.pack()


# ============================================================
# GENERATE GRAPH
# ============================================================

def generate_graph():

    entry = entry_combo.get()
    destination = destination_combo.get()

    if not entry or not destination:

        messagebox.showwarning(
            "Input Required",
            "Please select both Entry Place and Destination."
        )

        return

    create_graph_window(
        entry,
        destination
    )


# ============================================================
# ============================================================
# DATA ANALYSIS AND PREPROCESSING
# ============================================================
# ============================================================

def show_data_analysis():

    window = tk.Toplevel(root_window)

    window.title(
        "Data Analysis and Preprocessing"
    )

    window.geometry(
        "1200x850"
    )

    window.configure(
        bg="#F5F7FF"
    )

    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        window,
        bg="#7B1FA2",
        height=85
    )

    header.pack(
        fill="x"
    )

    tk.Label(
        header,
        text="DATA ANALYSIS & PREPROCESSING",
        font=("Arial", 23, "bold"),
        bg="#7B1FA2",
        fg="white"
    ).pack(
        pady=(14, 3)
    )

    tk.Label(
        header,
        text="Dataset validation, cleaning and statistical analysis",
        font=("Arial", 11),
        bg="#7B1FA2",
        fg="white"
    ).pack()

    # ========================================================
    # DATA CLEANING SECTION
    # ========================================================

    cleaning_frame = tk.LabelFrame(
        window,
        text=" 1. DATA CLEANING / VALIDATION ",
        font=("Arial", 13, "bold"),
        bg="#E3F2FD",
        fg="#1565C0",
        padx=15,
        pady=12
    )

    cleaning_frame.pack(
        fill="x",
        padx=25,
        pady=15
    )

    total_records = len(destinations)

    missing_values = 0
    duplicate_records = 0
    invalid_costs = 0
    invalid_ratings = 0

    # --------------------------------------------------------
    # Missing value checking
    # --------------------------------------------------------

    for item in destinations:

        for value in item:

            if value is None or value == "":
                missing_values += 1

    # --------------------------------------------------------
    # Duplicate checking
    # --------------------------------------------------------

    seen_records = set()

    for item in destinations:

        if item in seen_records:
            duplicate_records += 1

        else:
            seen_records.add(item)

    # --------------------------------------------------------
    # Cost validation
    # --------------------------------------------------------

    for item in destinations:

        cost = item[2]

        if not isinstance(cost, (int, float)):
            invalid_costs += 1

        elif cost <= 0:
            invalid_costs += 1

    # --------------------------------------------------------
    # Rating validation
    # --------------------------------------------------------

    for item in destinations:

        rating = item[4]

        if not isinstance(rating, (int, float)):
            invalid_ratings += 1

        elif rating < 0 or rating > 5:
            invalid_ratings += 1

    cleaning_items = [
        ("Total Records", total_records, "#1565C0"),
        ("Missing Values", missing_values, "#2E7D32"),
        ("Duplicate Records", duplicate_records, "#2E7D32"),
        ("Invalid Costs", invalid_costs, "#2E7D32"),
        ("Invalid Ratings", invalid_ratings, "#2E7D32")
    ]

    for index, (label, value, color) in enumerate(
        cleaning_items
    ):

        card = tk.Frame(
            cleaning_frame,
            bg="white",
            bd=1,
            relief="solid"
        )

        card.grid(
            row=0,
            column=index,
            padx=8,
            pady=5,
            sticky="nsew"
        )

        cleaning_frame.grid_columnconfigure(
            index,
            weight=1
        )

        tk.Label(
            card,
            text=label,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#374151"
        ).pack(
            pady=(8, 3)
        )

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 20, "bold"),
            bg="white",
            fg=color
        ).pack(
            pady=(0, 8)
        )

    # ========================================================
    # DATASET STATISTICS
    # ========================================================

    costs = [
        item[2]
        for item in destinations
    ]

    ratings = [
        item[4]
        for item in destinations
    ]

    average_cost = sum(costs) / len(costs)
    minimum_cost = min(costs)
    maximum_cost = max(costs)

    average_rating = sum(ratings) / len(ratings)
    minimum_rating = min(ratings)
    maximum_rating = max(ratings)

    statistics_frame = tk.LabelFrame(
        window,
        text=" 2. DATASET STATISTICS ",
        font=("Arial", 13, "bold"),
        bg="#FCE4EC",
        fg="#AD1457",
        padx=15,
        pady=12
    )

    statistics_frame.pack(
        fill="x",
        padx=25,
        pady=5
    )

    statistics = [
        ("Average Cost", f"₹{average_cost:,.2f}"),
        ("Minimum Cost", f"₹{minimum_cost:,}"),
        ("Maximum Cost", f"₹{maximum_cost:,}"),
        ("Average Rating", f"{average_rating:.2f} / 5"),
        ("Minimum Rating", f"{minimum_rating} / 5"),
        ("Maximum Rating", f"{maximum_rating} / 5")
    ]

    for index, (label, value) in enumerate(
        statistics
    ):

        row = index // 3
        column = index % 3

        tk.Label(
            statistics_frame,
            text=label,
            font=("Arial", 10, "bold"),
            bg="#FCE4EC",
            fg="#555555"
        ).grid(
            row=row * 2,
            column=column,
            padx=30,
            pady=(5, 0)
        )

        tk.Label(
            statistics_frame,
            text=value,
            font=("Arial", 13, "bold"),
            bg="#FCE4EC",
            fg="#AD1457"
        ).grid(
            row=row * 2 + 1,
            column=column,
            padx=30,
            pady=(0, 8)
        )

        statistics_frame.grid_columnconfigure(
            column,
            weight=1
        )

    # ========================================================
    # GRAPH SECTION
    # ========================================================

    graph_frame = tk.LabelFrame(
        window,
        text=" 3. VISUAL DATA ANALYSIS ",
        font=("Arial", 13, "bold"),
        bg="#FFFFFF",
        fg="#6A1B9A",
        padx=10,
        pady=10
    )

    graph_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=12
    )

    # ========================================================
    # COST GRAPH
    # ========================================================

    cost_canvas = tk.Canvas(
        graph_frame,
        width=530,
        height=330,
        bg="white",
        highlightthickness=1,
        highlightbackground="#90CAF9"
    )

    cost_canvas.pack(
        side="left",
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    cost_canvas.create_text(
        265,
        25,
        text="COST ANALYSIS",
        font=("Arial", 15, "bold"),
        fill="#1565C0"
    )

    cost_canvas.create_text(
        265,
        48,
        text="Estimated travel cost per destination",
        font=("Arial", 9),
        fill="#666666"
    )

    # Graph dimensions
    graph_left = 55
    graph_bottom = 280
    graph_top = 75
    graph_right = 510

    cost_canvas.create_line(
        graph_left,
        graph_top,
        graph_left,
        graph_bottom,
        fill="#555555",
        width=2
    )

    cost_canvas.create_line(
        graph_left,
        graph_bottom,
        graph_right,
        graph_bottom,
        fill="#555555",
        width=2
    )

    max_cost = max(costs)

    bar_width = 48

    usable_width = graph_right - graph_left

    spacing = usable_width / len(destinations)

    cost_colors = [
        "#42A5F5",
        "#7E57C2",
        "#EC407A",
        "#EF5350",
        "#26A69A",
        "#AB47BC"
    ]

    for index, item in enumerate(destinations):

        place = item[0]
        cost = item[2]

        bar_height = (
            cost / max_cost
        ) * 185

        x1 = (
            graph_left
            + spacing * index
            + (spacing - bar_width) / 2
        )

        x2 = x1 + bar_width

        y1 = graph_bottom - bar_height

        y2 = graph_bottom

        cost_canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            fill=cost_colors[
                index % len(cost_colors)
            ],
            outline=""
        )

        cost_canvas.create_text(
            (x1 + x2) / 2,
            y1 - 10,
            text=f"{cost // 1000}K",
            font=("Arial", 8, "bold"),
            fill="#333333"
        )

        # Short destination label
        short_name = place.split()[0]

        cost_canvas.create_text(
            (x1 + x2) / 2,
            graph_bottom + 15,
            text=short_name,
            font=("Arial", 8),
            fill="#333333"
        )

    # ========================================================
    # RATING GRAPH
    # ========================================================

    rating_canvas = tk.Canvas(
        graph_frame,
        width=530,
        height=330,
        bg="white",
        highlightthickness=1,
        highlightbackground="#F48FB1"
    )

    rating_canvas.pack(
        side="right",
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    rating_canvas.create_text(
        265,
        25,
        text="RATING ANALYSIS",
        font=("Arial", 15, "bold"),
        fill="#AD1457"
    )

    rating_canvas.create_text(
        265,
        48,
        text="Rating of each tourist destination",
        font=("Arial", 9),
        fill="#666666"
    )

    rating_canvas.create_line(
        graph_left,
        graph_top,
        graph_left,
        graph_bottom,
        fill="#555555",
        width=2
    )

    rating_canvas.create_line(
        graph_left,
        graph_bottom,
        graph_right,
        graph_bottom,
        fill="#555555",
        width=2
    )

    # Rating scale
    for rating_value in range(1, 6):

        y = (
            graph_bottom
            - ((rating_value / 5) * 185)
        )

        rating_canvas.create_line(
            graph_left - 5,
            y,
            graph_right,
            y,
            fill="#EEEEEE",
            width=1
        )

        rating_canvas.create_text(
            graph_left - 20,
            y,
            text=str(rating_value),
            font=("Arial", 8),
            fill="#555555"
        )

    rating_colors = [
        "#EC407A",
        "#AB47BC",
        "#42A5F5",
        "#EF5350",
        "#26A69A",
        "#7E57C2"
    ]

    for index, item in enumerate(destinations):

        place = item[0]
        rating = item[4]

        bar_height = (
            rating / 5
        ) * 185

        x1 = (
            graph_left
            + spacing * index
            + (spacing - bar_width) / 2
        )

        x2 = x1 + bar_width

        y1 = graph_bottom - bar_height

        y2 = graph_bottom

        rating_canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            fill=rating_colors[
                index % len(rating_colors)
            ],
            outline=""
        )

        rating_canvas.create_text(
            (x1 + x2) / 2,
            y1 - 10,
            text=str(rating),
            font=("Arial", 8, "bold"),
            fill="#333333"
        )

        short_name = place.split()[0]

        rating_canvas.create_text(
            (x1 + x2) / 2,
            graph_bottom + 15,
            text=short_name,
            font=("Arial", 8),
            fill="#333333"
        )

    # ========================================================
    # ANALYSIS SUMMARY
    # ========================================================

    conclusion_frame = tk.Frame(
        window,
        bg="#EDE7F6",
        bd=1,
        relief="solid"
    )

    conclusion_frame.pack(
        fill="x",
        padx=25,
        pady=(0, 15)
    )

    tk.Label(
        conclusion_frame,
        text="4. ANALYSIS SUMMARY",
        font=("Arial", 12, "bold"),
        bg="#EDE7F6",
        fg="#6A1B9A"
    ).pack(
        anchor="w",
        padx=15,
        pady=(8, 3)
    )

    summary_text = (
        "• The dataset contains "
        f"{total_records} destination records.\n"
        "• Missing values, duplicate records, invalid costs "
        "and invalid ratings were checked.\n"
        "• No invalid records were found in the current dataset.\n"
        "• Cost analysis shows the difference in estimated "
        "travel expenses between destinations.\n"
        "• Rating analysis helps compare the popularity and "
        "quality ratings of destinations.\n"
        "• The validated dataset is then used for the "
        "searching, sorting and graph algorithms."
    )

    tk.Label(
        conclusion_frame,
        text=summary_text,
        font=("Arial", 9),
        bg="#EDE7F6",
        fg="#374151",
        justify="left"
    ).pack(
        anchor="w",
        padx=15,
        pady=(0, 10)
    )


# ============================================================
# ============================================================
# PHASE 3 - SEARCHING AND SORTING
# ============================================================
# ============================================================


# ------------------------------------------------------------
# LINEAR SEARCH
# ------------------------------------------------------------

def linear_search(data, target):

    for i, item in enumerate(data):

        if item[1].lower() == target.lower():
            return i

    return -1


# ------------------------------------------------------------
# BINARY SEARCH
# ------------------------------------------------------------

def binary_search(data, target):

    low = 0
    high = len(data) - 1

    while low <= high:

        mid = (low + high) // 2

        current_city = data[mid][1].lower()

        if current_city == target.lower():

            return mid

        elif current_city < target.lower():

            low = mid + 1

        else:

            high = mid - 1

    return -1


# ------------------------------------------------------------
# INSERTION SORT - STEP GENERATOR
# ------------------------------------------------------------

def insertion_sort_steps(data):

    arr = list(data)

    steps = []

    # Initial state
    steps.append(arr.copy())

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j][2] > key[2]:

            arr[j + 1] = arr[j]

            steps.append(arr.copy())

            j -= 1

        arr[j + 1] = key

        steps.append(arr.copy())

    return steps


# ------------------------------------------------------------
# MERGE SORT - STEP GENERATOR
# ------------------------------------------------------------

def merge_sort_steps(data):

    arr = list(data)
    steps = [arr.copy()]

    def merge(left, mid, right):

        left_part = arr[left:mid + 1]
        right_part = arr[mid + 1:right + 1]

        i = 0
        j = 0
        k = left

        while i < len(left_part) and j < len(right_part):

            if left_part[i][2] <= right_part[j][2]:

                arr[k] = left_part[i]
                i += 1

            else:

                arr[k] = right_part[j]
                j += 1

            steps.append(arr.copy())

            k += 1

        while i < len(left_part):

            arr[k] = left_part[i]

            i += 1
            k += 1

            steps.append(arr.copy())

        while j < len(right_part):

            arr[k] = right_part[j]

            j += 1
            k += 1

            steps.append(arr.copy())

    def merge_sort(left, right):

        if left >= right:
            return

        mid = (left + right) // 2

        merge_sort(left, mid)
        merge_sort(mid + 1, right)

        merge(left, mid, right)

    merge_sort(0, len(arr) - 1)

    return steps


# ------------------------------------------------------------
# QUICK SORT - STEP GENERATOR
# ------------------------------------------------------------

def quick_sort_steps(data):

    arr = list(data)
    steps = [arr.copy()]

    def partition(low, high):

        pivot = arr[high][2]

        i = low - 1

        for j in range(low, high):

            if arr[j][2] <= pivot:

                i += 1

                if i != j:

                    arr[i], arr[j] = arr[j], arr[i]

                    steps.append(arr.copy())

        if i + 1 != high:

            arr[i + 1], arr[high] = arr[high], arr[i + 1]

            steps.append(arr.copy())

        return i + 1

    def quick_sort(low, high):

        if low < high:

            pivot_index = partition(
                low,
                high
            )

            quick_sort(
                low,
                pivot_index - 1
            )

            quick_sort(
                pivot_index + 1,
                high
            )

    quick_sort(
        0,
        len(arr) - 1
    )

    return steps


# ------------------------------------------------------------
# HEAP SORT - STEP GENERATOR
# ------------------------------------------------------------

def heap_sort_steps(data):

    arr = list(data)
    steps = [arr.copy()]

    def heapify(n, i):

        largest = i

        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and arr[left][2] > arr[largest][2]:
            largest = left

        if right < n and arr[right][2] > arr[largest][2]:
            largest = right

        if largest != i:

            arr[i], arr[largest] = arr[largest], arr[i]

            steps.append(arr.copy())

            heapify(
                n,
                largest
            )

    n = len(arr)

    # Build max heap
    for i in range(
        n // 2 - 1,
        -1,
        -1
    ):

        heapify(
            n,
            i
        )

    # Extract elements
    for i in range(
        n - 1,
        0,
        -1
    ):

        arr[0], arr[i] = arr[i], arr[0]

        steps.append(arr.copy())

        heapify(
            i,
            0
        )

    return steps


# ============================================================
# PHASE 3 WINDOW
# ============================================================

def show_phase3():

    window = tk.Toplevel(root_window)

    window.title(
        "Phase 3 - Searching and Sorting Operations"
    )

    window.geometry(
        "1200x780"
    )

    window.configure(
        bg="#F5F7FF"
    )

    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        window,
        bg="#1976D2",
        height=80
    )

    header.pack(
        fill="x"
    )

    tk.Label(
        header,
        text="PHASE 3",
        font=("Arial", 24, "bold"),
        bg="#1976D2",
        fg="white"
    ).pack(
        pady=(12, 0)
    )

    tk.Label(
        header,
        text="SEARCHING AND SORTING OPERATIONS",
        font=("Arial", 12, "bold"),
        bg="#1976D2",
        fg="white"
    ).pack(
        pady=(2, 10)
    )

    # ========================================================
    # SEARCH SECTION
    # ========================================================

    search_frame = tk.LabelFrame(
        window,
        text=" SEARCHING ",
        font=("Arial", 13, "bold"),
        bg="#E3F2FD",
        fg="#1565C0",
        padx=15,
        pady=12
    )

    search_frame.pack(
        fill="x",
        padx=20,
        pady=12
    )

    tk.Label(
        search_frame,
        text="Select City:",
        font=("Arial", 11, "bold"),
        bg="#E3F2FD"
    ).grid(
        row=0,
        column=0,
        padx=10,
        pady=5
    )

    search_combo = ttk.Combobox(
        search_frame,
        values=cities,
        state="readonly",
        width=20
    )

    search_combo.set(
        "Goa"
    )

    search_combo.grid(
        row=0,
        column=1,
        padx=10,
        pady=5
    )

    search_result = tk.Text(
        search_frame,
        height=4,
        width=70,
        font=("Consolas", 10),
        bg="white"
    )

    search_result.grid(
        row=0,
        column=5,
        rowspan=2,
        padx=20,
        pady=5
    )

    # --------------------------------------------------------
    # LINEAR SEARCH BUTTON
    # --------------------------------------------------------

    def run_linear_search():

        target = search_combo.get()

        index = linear_search(
            destinations,
            target
        )

        search_result.delete(
            "1.0",
            tk.END
        )

        if index != -1:

            item = destinations[index]

            search_result.insert(
                tk.END,
                "LINEAR SEARCH\n\n"
            )

            search_result.insert(
                tk.END,
                f"Target City : {target}\n"
            )

            search_result.insert(
                tk.END,
                f"Found at index : {index}\n"
            )

            search_result.insert(
                tk.END,
                f"Destination : {item[0]}\n"
            )

            search_result.insert(
                tk.END,
                f"Cost : ₹{item[2]:,}\n"
            )

        else:

            search_result.insert(
                tk.END,
                "City not found."
            )

    # --------------------------------------------------------
    # BINARY SEARCH BUTTON
    # --------------------------------------------------------

    def run_binary_search():

        target = search_combo.get()

        # Binary search requires sorted data.
        sorted_by_city = sorted(
            destinations,
            key=lambda x: x[1].lower()
        )

        index = binary_search(
            sorted_by_city,
            target
        )

        search_result.delete(
            "1.0",
            tk.END
        )

        search_result.insert(
            tk.END,
            "BINARY SEARCH\n\n"
        )

        search_result.insert(
            tk.END,
            "Data sorted alphabetically by city.\n\n"
        )

        if index != -1:

            item = sorted_by_city[index]

            search_result.insert(
                tk.END,
                f"Target City : {target}\n"
            )

            search_result.insert(
                tk.END,
                f"Found at sorted index : {index}\n"
            )

            search_result.insert(
                tk.END,
                f"Destination : {item[0]}\n"
            )

            search_result.insert(
                tk.END,
                f"Cost : ₹{item[2]:,}\n"
            )

        else:

            search_result.insert(
                tk.END,
                "City not found."
            )

    tk.Button(
        search_frame,
        text="Linear Search",
        command=run_linear_search,
        bg="#2196F3",
        fg="white",
        font=("Arial", 10, "bold"),
        width=16,
        relief="flat"
    ).grid(
        row=0,
        column=2,
        padx=5
    )

    tk.Button(
        search_frame,
        text="Binary Search",
        command=run_binary_search,
        bg="#7B1FA2",
        fg="white",
        font=("Arial", 10, "bold"),
        width=16,
        relief="flat"
    ).grid(
        row=0,
        column=3,
        padx=5
    )

    # ========================================================
    # SORTING SECTION
    # ========================================================

    sort_frame = tk.LabelFrame(
        window,
        text=" SORTING - ANIMATED ",
        font=("Arial", 13, "bold"),
        bg="#F3E5F5",
        fg="#7B1FA2",
        padx=15,
        pady=12
    )

    sort_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    tk.Label(
        sort_frame,
        text="Sorting is performed using DESTINATION COST",
        font=("Arial", 11, "bold"),
        bg="#F3E5F5",
        fg="#6A1B9A"
    ).pack(
        pady=5
    )

    tk.Label(
        sort_frame,
        text="Watch the complete destination records move at every step.",
        font=("Arial", 10),
        bg="#F3E5F5",
        fg="#555555"
    ).pack(
        pady=(0, 8)
    )

    # ========================================================
    # STATUS
    # ========================================================

    status_label = tk.Label(
        sort_frame,
        text="Choose a sorting algorithm to start animation.",
        font=("Arial", 11, "bold"),
        bg="#F3E5F5",
        fg="#333333"
    )

    status_label.pack(
        pady=5
    )

    # ========================================================
    # RESULT TABLE
    # ========================================================

    table_frame = tk.Frame(
        sort_frame,
        bg="white"
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    columns = (
        "No.",
        "Destination",
        "City",
        "Cost",
        "Rating",
        "Category"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=10
    )

    tree.heading(
        "No.",
        text="No."
    )

    tree.heading(
        "Destination",
        text="Destination"
    )

    tree.heading(
        "City",
        text="City"
    )

    tree.heading(
        "Cost",
        text="Cost"
    )

    tree.heading(
        "Rating",
        text="Rating"
    )

    tree.heading(
        "Category",
        text="Category"
    )

    tree.column(
        "No.",
        width=50,
        anchor="center"
    )

    tree.column(
        "Destination",
        width=220,
        anchor="center"
    )

    tree.column(
        "City",
        width=120,
        anchor="center"
    )

    tree.column(
        "Cost",
        width=120,
        anchor="center"
    )

    tree.column(
        "Rating",
        width=100,
        anchor="center"
    )

    tree.column(
        "Category",
        width=140,
        anchor="center"
    )

    tree.pack(
        side="left",
        fill="both",
        expand=True
    )

    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    tree.configure(
        yscrollcommand=scrollbar.set
    )

    # ========================================================
    # ANIMATION CONTROL
    # ========================================================

    animation = {
        "job": None,
        "steps": [],
        "index": 0,
        "algorithm": ""
    }

    def stop_animation():

        if animation["job"] is not None:

            try:
                window.after_cancel(
                    animation["job"]
                )
            except:
                pass

            animation["job"] = None

        status_label.config(
            text="Animation stopped.",
            fg="#D32F2F"
        )

    def display_sort_step(data, step_number, total_steps):

        for item in tree.get_children():

            tree.delete(item)

        for i, item in enumerate(data, 1):

            place, city, cost, time, rating, category = item

            tree.insert(
                "",
                "end",
                values=(
                    i,
                    place,
                    city,
                    f"₹{cost:,}",
                    rating,
                    category
                )
            )

        status_label.config(
            text=(
                f"{animation['algorithm']}  |  "
                f"Step {step_number} / {total_steps}"
            ),
            fg="#6A1B9A"
        )

    def start_sort_animation(
        algorithm_name,
        steps
    ):

        stop_animation()

        if not steps:
            return

        animation["steps"] = steps
        animation["index"] = 0
        animation["algorithm"] = algorithm_name

        total_steps = len(steps)

        def animate():

            index = animation["index"]

            if index >= total_steps:

                status_label.config(
                    text=(
                        f"{algorithm_name} completed! "
                        f"Final order is sorted by cost."
                    ),
                    fg="#2E7D32"
                )

                animation["job"] = None

                return

            display_sort_step(
                animation["steps"][index],
                index + 1,
                total_steps
            )

            animation["index"] += 1

            animation["job"] = window.after(
                1000,
                animate
            )

        animate()

    # ========================================================
    # SHOW INITIAL DATA
    # ========================================================

    def show_initial_data():

        stop_animation()

        animation["algorithm"] = ""

        for item in tree.get_children():

            tree.delete(item)

        for i, item in enumerate(
            destinations,
            1
        ):

            place, city, cost, time, rating, category = item

            tree.insert(
                "",
                "end",
                values=(
                    i,
                    place,
                    city,
                    f"₹{cost:,}",
                    rating,
                    category
                )
            )

        status_label.config(
            text="Original destination order",
            fg="#333333"
        )

    show_initial_data()

    # ========================================================
    # SORT BUTTONS
    # ========================================================

    button_frame = tk.Frame(
        sort_frame,
        bg="#F3E5F5"
    )

    button_frame.pack(
        pady=10
    )

    def run_insertion():

        steps = insertion_sort_steps(
            destinations
        )

        start_sort_animation(
            "INSERTION SORT",
            steps
        )

    def run_merge():

        steps = merge_sort_steps(
            destinations
        )

        start_sort_animation(
            "MERGE SORT",
            steps
        )

    def run_quick():

        steps = quick_sort_steps(
            destinations
        )

        start_sort_animation(
            "QUICK SORT",
            steps
        )

    def run_heap():

        steps = heap_sort_steps(
            destinations
        )

        start_sort_animation(
            "HEAP SORT",
            steps
        )

    tk.Button(
        button_frame,
        text="Insertion Sort",
        command=run_insertion,
        bg="#43A047",
        fg="white",
        font=("Arial", 10, "bold"),
        width=17,
        height=2,
        relief="flat"
    ).grid(
        row=0,
        column=0,
        padx=6
    )

    tk.Button(
        button_frame,
        text="Merge Sort",
        command=run_merge,
        bg="#2196F3",
        fg="white",
        font=("Arial", 10, "bold"),
        width=17,
        height=2,
        relief="flat"
    ).grid(
        row=0,
        column=1,
        padx=6
    )

    tk.Button(
        button_frame,
        text="Quick Sort",
        command=run_quick,
        bg="#7B1FA2",
        fg="white",
        font=("Arial", 10, "bold"),
        width=17,
        height=2,
        relief="flat"
    ).grid(
        row=0,
        column=2,
        padx=6
    )

    tk.Button(
        button_frame,
        text="Heap Sort",
        command=run_heap,
        bg="#EF6C00",
        fg="white",
        font=("Arial", 10, "bold"),
        width=17,
        height=2,
        relief="flat"
    ).grid(
        row=0,
        column=3,
        padx=6
    )

    tk.Button(
        button_frame,
        text="⏹ Stop",
        command=stop_animation,
        bg="#D32F2F",
        fg="white",
        font=("Arial", 10, "bold"),
        width=12,
        height=2,
        relief="flat"
    ).grid(
        row=0,
        column=4,
        padx=6
    )

    tk.Button(
        button_frame,
        text="↻ Reset",
        command=show_initial_data,
        bg="#455A64",
        fg="white",
        font=("Arial", 10, "bold"),
        width=12,
        height=2,
        relief="flat"
    ).grid(
        row=0,
        column=5,
        padx=6
    )

    # ========================================================
    # CLOSE PHASE 3 SAFELY
    # ========================================================

    def close_phase3():

        stop_animation()

        window.destroy()

    window.protocol(
        "WM_DELETE_WINDOW",
        close_phase3
    )

# ============================================================
# PHASE 4 - ALGORITHMIC PROBLEM SOLVING
# ============================================================

def get_travel_hours(item):
    """Convert the existing travel-time values into hours."""
    value = item[3].strip().lower()

    if "day" in value:
        return int(value.split()[0]) * 24

    return int(value.split()[0])


def show_phase4():
    window = tk.Toplevel(root_window)
    window.title("Phase 4 - Algorithmic Problem Solving")
    window.geometry("1150x800")
    window.configure(bg="#F5F7FF")

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    header = tk.Frame(window, bg="#C2185B")
    header.pack(fill="x")

    tk.Label(
        header,
        text="PHASE 4",
        font=("Arial", 24, "bold"),
        bg="#C2185B",
        fg="white"
    ).pack(pady=(12, 2))

    tk.Label(
        header,
        text="ALGORITHMIC PROBLEM SOLVING",
        font=("Arial", 13, "bold"),
        bg="#C2185B",
        fg="white"
    ).pack(pady=(0, 5))

    tk.Label(
        header,
        text="Greedy Algorithms | Dynamic Programming | Backtracking",
        font=("Arial", 10),
        bg="#C2185B",
        fg="white"
    ).pack(pady=(0, 12))

    # --------------------------------------------------------
    # INPUTS
    # --------------------------------------------------------

    input_frame = tk.LabelFrame(
        window,
        text=" TRAVEL CONSTRAINTS ",
        font=("Arial", 12, "bold"),
        bg="#FCE4EC",
        fg="#AD1457",
        padx=12,
        pady=10
    )
    input_frame.pack(fill="x", padx=20, pady=12)

    tk.Label(
        input_frame,
        text="Budget (₹):",
        bg="#FCE4EC",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=0, padx=8, pady=8)

    budget_entry = tk.Entry(input_frame, width=14, font=("Arial", 11))
    budget_entry.insert(0, "20000")
    budget_entry.grid(row=0, column=1, padx=8, pady=8)

    tk.Label(
        input_frame,
        text="Max Travel Hours:",
        bg="#FCE4EC",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=2, padx=8, pady=8)

    time_entry = tk.Entry(input_frame, width=12, font=("Arial", 11))
    time_entry.insert(0, "24")
    time_entry.grid(row=0, column=3, padx=8, pady=8)

    tk.Label(
        input_frame,
        text="Max Destinations:",
        bg="#FCE4EC",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=4, padx=8, pady=8)

    count_entry = tk.Entry(input_frame, width=8, font=("Arial", 11))
    count_entry.insert(0, "3")
    count_entry.grid(row=0, column=5, padx=8, pady=8)

    # --------------------------------------------------------
    # OUTPUT
    # --------------------------------------------------------

    output_frame = tk.LabelFrame(
        window,
        text=" ALGORITHM RESULTS ",
        font=("Arial", 12, "bold"),
        bg="white",
        fg="#6A1B9A",
        padx=10,
        pady=10
    )
    output_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=(0, 12)
    )

    result_text = tk.Text(
        output_frame,
        font=("Consolas", 10),
        bg="#FFFFFF",
        fg="#263238",
        wrap="word",
        height=20
    )
    result_text.pack(fill="both", expand=True)

    result_text.tag_config(
        "title",
        font=("Arial", 15, "bold"),
        foreground="#C2185B"
    )

    result_text.tag_config(
        "success",
        foreground="#2E7D32",
        font=("Arial", 10, "bold")
    )

    def show_result(title, lines):
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, title + "\n", "title")
        result_text.insert(tk.END, "=" * 65 + "\n\n")

        for line in lines:
            result_text.insert(tk.END, str(line) + "\n")

    def read_inputs():
        try:
            budget = int(budget_entry.get())
            max_hours = int(time_entry.get())
            max_count = int(count_entry.get())

            if budget < 0 or max_hours < 0:
                raise ValueError

            if not 1 <= max_count <= len(destinations):
                messagebox.showwarning(
                    "Invalid Input",
                    f"Maximum destinations must be between 1 and "
                    f"{len(destinations)}."
                )
                return None

            return budget, max_hours, max_count

        except ValueError:
            messagebox.showwarning(
                "Invalid Input",
                "Enter valid whole numbers for all three fields."
            )
            return None

    # --------------------------------------------------------
    # SHARED RESULT DISPLAY
    # --------------------------------------------------------

    def display_itinerary(title, selected, budget, max_hours):
        lines = [
            f"Available budget: ₹{budget:,}",
            f"Maximum travel time: {max_hours} hours",
            "",
            "SELECTED DESTINATIONS:"
        ]

        total_cost = 0
        total_hours = 0

        for index, item in enumerate(selected, 1):
            place, city, cost, travel_time, rating, category = item
            hours = get_travel_hours(item)

            total_cost += cost
            total_hours += hours

            lines.extend([
                f"{index}. {place} ({city})",
                f"   Cost: ₹{cost:,}",
                f"   Travel time: {travel_time}",
                f"   Rating: {rating}/5",
                f"   Category: {category}",
                ""
            ])

        lines.extend([
            "-" * 50,
            f"Number of destinations: {len(selected)}",
            f"Total cost: ₹{total_cost:,}",
            f"Remaining budget: ₹{budget - total_cost:,}",
            f"Total travel time: {total_hours} hours",
            f"Remaining time: {max_hours - total_hours} hours"
        ])

        show_result(title, lines)

    # --------------------------------------------------------
    # 1. GREEDY - BUDGET SELECTION
    # --------------------------------------------------------

    def run_greedy_budget():
        values = read_inputs()
        if values is None:
            return

        budget, max_hours, max_count = values

        # Greedily select the highest rating per rupee.
        ordered = sorted(
            destinations,
            key=lambda item: (
                item[4] / item[2],
                item[4]
            ),
            reverse=True
        )

        selected = []
        total_cost = 0

        for item in ordered:
            if (
                len(selected) < max_count
                and total_cost + item[2] <= budget
            ):
                selected.append(item)
                total_cost += item[2]

        display_itinerary(
            "GREEDY ALGORITHM - BUDGET SELECTION",
            selected,
            budget,
            max_hours
        )

    # --------------------------------------------------------
    # 2. GREEDY - TRAVEL-TIME SELECTION
    # --------------------------------------------------------

    def run_greedy_time():
        values = read_inputs()
        if values is None:
            return

        budget, max_hours, max_count = values

        ordered = sorted(
            destinations,
            key=lambda item: (
                item[4] / get_travel_hours(item),
                item[4]
            ),
            reverse=True
        )

        selected = []
        total_cost = 0
        total_hours = 0

        for item in ordered:
            hours = get_travel_hours(item)

            if (
                len(selected) < max_count
                and total_cost + item[2] <= budget
                and total_hours + hours <= max_hours
            ):
                selected.append(item)
                total_cost += item[2]
                total_hours += hours

        display_itinerary(
            "GREEDY ALGORITHM - TRAVEL-TIME SELECTION",
            selected,
            budget,
            max_hours
        )

    # --------------------------------------------------------
    # 3. DYNAMIC PROGRAMMING - BUDGET OPTIMIZATION
    # --------------------------------------------------------

    def run_dynamic_programming():
        values = read_inputs()
        if values is None:
            return

        budget, max_hours, max_count = values

        # Use ₹1,000 units to keep the DP table small.
        # Round each cost upward to avoid exceeding the budget.
        unit = 1000
        capacity = budget // unit
        n = len(destinations)

        weights = [
            (item[2] + unit - 1) // unit
            for item in destinations
        ]

        # dp[i][w][k] stores the maximum rating achievable
        # with the first i destinations, budget w, and at
        # most k destinations.
        dp = [
            [
                [0.0] * (max_count + 1)
                for _ in range(capacity + 1)
            ]
            for _ in range(n + 1)
        ]

        for i in range(1, n + 1):
            item = destinations[i - 1]
            weight = weights[i - 1]
            rating = item[4]

            for w in range(capacity + 1):
                for k in range(max_count + 1):
                    dp[i][w][k] = dp[i - 1][w][k]

                    if k > 0 and weight <= w:
                        dp[i][w][k] = max(
                            dp[i][w][k],
                            dp[i - 1][w - weight][k - 1] + rating
                        )

        # Recover the chosen destinations.
        selected = []
        w = capacity
        k = max_count

        for i in range(n, 0, -1):
            if k == 0:
                break

            if dp[i][w][k] > dp[i - 1][w][k]:
                selected.append(destinations[i - 1])
                w -= weights[i - 1]
                k -= 1

        selected.reverse()

        display_itinerary(
            "DYNAMIC PROGRAMMING - BUDGET OPTIMIZATION",
            selected,
            budget,
            max_hours
        )

        result_text.insert(
            tk.END,
            "\nNote: This optimization maximizes combined ratings "
            "within the budget and destination-count limit. "
            "Travel time is reported but is not a DP constraint.\n"
        )

    # --------------------------------------------------------
    # 4. BACKTRACKING - FIND BEST VALID ITINERARY
    # --------------------------------------------------------

    def run_backtracking():
        values = read_inputs()
        if values is None:
            return

        budget, max_hours, max_count = values

        best_selection = []
        best_rating = -1.0
        best_cost = 0
        current = []

        def search(index, cost, hours, rating):
            nonlocal best_selection, best_rating, best_cost

            if (
                rating > best_rating
                or (
                    rating == best_rating
                    and cost < best_cost
                )
            ):
                best_rating = rating
                best_cost = cost
                best_selection = current.copy()

            if index >= len(destinations):
                return

            if len(current) >= max_count:
                return

            for i in range(index, len(destinations)):
                item = destinations[i]
                item_hours = get_travel_hours(item)

                if (
                    cost + item[2] <= budget
                    and hours + item_hours <= max_hours
                ):
                    current.append(item)

                    search(
                        i + 1,
                        cost + item[2],
                        hours + item_hours,
                        rating + item[4]
                    )

                    current.pop()

        search(0, 0, 0, 0.0)

        display_itinerary(
            "BACKTRACKING - BEST VALID ITINERARY",
            best_selection,
            budget,
            max_hours
        )

        result_text.insert(
            tk.END,
            "\nBacktracking explores valid combinations and "
            "chooses the combination with the highest combined "
            "rating, subject to both constraints.\n"
        )

    # --------------------------------------------------------
    # 5. FINAL RECOMMENDATION
    # --------------------------------------------------------

    def run_final_recommendation():
        values = read_inputs()
        if values is None:
            return

        budget, max_hours, max_count = values

        eligible = [
            item for item in destinations
            if (
                item[2] <= budget
                and get_travel_hours(item) <= max_hours
            )
        ]

        if not eligible:
            show_result(
                "FINAL DESTINATION RECOMMENDATION",
                [
                    "No destination meets both constraints.",
                    "",
                    "Try increasing the budget or travel-time limit."
                ]
            )
            return

        eligible.sort(
            key=lambda item: (
                -item[4],
                item[2],
                get_travel_hours(item)
            )
        )

        selected = eligible[:max_count]

        # Ensure the recommended group fits the combined limits.
        # Select the best valid group by backtracking.
        best_selection = []
        best_rating = -1.0
        current = []

        def find_group(index, cost, hours, rating):
            nonlocal best_selection, best_rating

            if rating > best_rating:
                best_rating = rating
                best_selection = current.copy()

            if index >= len(eligible) or len(current) >= max_count:
                return

            for i in range(index, len(eligible)):
                item = eligible[i]
                item_hours = get_travel_hours(item)

                if (
                    cost + item[2] <= budget
                    and hours + item_hours <= max_hours
                ):
                    current.append(item)

                    find_group(
                        i + 1,
                        cost + item[2],
                        hours + item_hours,
                        rating + item[4]
                    )

                    current.pop()

        find_group(0, 0, 0, 0.0)

        display_itinerary(
            "FINAL RECOMMENDATION - BUDGET AND TIME",
            best_selection,
            budget,
            max_hours
        )

        result_text.insert(
            tk.END,
            "\nThe recommended group satisfies both the combined "
            "budget and travel-time limits.\n"
        )

    # --------------------------------------------------------
    # 6. COMPLETE PHASE 4 REPORT
    # --------------------------------------------------------

    def run_all():
        values = read_inputs()
        if values is None:
            return

        budget, max_hours, max_count = values

        result_text.delete("1.0", tk.END)

        run_greedy_budget()
        result_text.insert(tk.END, "\n\n")

        run_greedy_time()
        result_text.insert(tk.END, "\n\n")

        run_dynamic_programming()
        result_text.insert(tk.END, "\n\n")

        run_backtracking()
        result_text.insert(tk.END, "\n\n")

        run_final_recommendation()

    # --------------------------------------------------------
    # BUTTONS
    # --------------------------------------------------------

    buttons = tk.Frame(window, bg="#F5F7FF")
    buttons.pack(fill="x", padx=20, pady=(0, 15))

    button_specs = [
        ("Greedy: Budget", run_greedy_budget, "#2196F3"),
        ("Greedy: Time", run_greedy_time, "#0097A7"),
        ("Dynamic Programming", run_dynamic_programming, "#7B1FA2"),
        ("Backtracking", run_backtracking, "#E91E63"),
        ("Final Recommendation", run_final_recommendation, "#43A047"),
        ("Run All", run_all, "#EF6C00")
    ]

    for index, (label, command, color) in enumerate(button_specs):
        tk.Button(
            buttons,
            text=label,
            command=command,
            bg=color,
            fg="white",
            activeforeground="white",
            font=("Arial", 9, "bold"),
            height=2,
            relief="flat",
            wraplength=145
        ).grid(
            row=index // 3,
            column=index % 3,
            padx=5,
            pady=5,
            sticky="ew"
        )

    for column in range(3):
        buttons.grid_columnconfigure(column, weight=1)

    show_result(
        "PHASE 4 - READY",
        [
            "Enter your budget, maximum travel hours, and maximum",
            "number of destinations.",
            "",
            "Choose an algorithm button to generate results.",
            "",
            "Travel-time values use the hours already stored in",
            "your destination dataset."
        ]
    )


# ============================================================
# END OF PHASE 4
# ============================================================


# ============================================================
# CLEAR OUTPUT
# ============================================================

def clear_output():

    output_text.delete(
        "1.0",
        tk.END
    )

    output_text.insert(
        tk.END,
        "Output cleared.\n"
    )


# ============================================================
# MAIN WINDOW
# ============================================================

root_window = tk.Tk()

root_window.title(
    "Smart Tourist Itinerary Planner"
)

root_window.geometry(
    "1050x850"
)

root_window.configure(
    bg="#F5F7FF"
)


# ============================================================
# MAIN HEADER
# ============================================================

main_header = tk.Frame(
    root_window,
    bg="#1976D2",
    height=100
)

main_header.pack(
    fill="x"
)

tk.Label(
    main_header,
    text="SMART TOURIST ITINERARY PLANNER",
    font=("Arial", 26, "bold"),
    bg="#1976D2",
    fg="white"
).pack(
    pady=(18, 3)
)

tk.Label(
    main_header,
    text="Data Structures Visualization System",
    font=("Arial", 12),
    bg="#1976D2",
    fg="white"
).pack()


# ============================================================
# INPUT FRAME
# ============================================================

input_frame = tk.LabelFrame(
    root_window,
    text=" TRAVEL INPUT ",
    font=("Arial", 13, "bold"),
    bg="#E3F2FD",
    fg="#1565C0",
    padx=15,
    pady=15
)

input_frame.pack(
    fill="x",
    padx=20,
    pady=15
)


# ============================================================
# ENTRY PLACE
# ============================================================

tk.Label(
    input_frame,
    text="Entry Place:",
    font=("Arial", 11, "bold"),
    bg="#E3F2FD"
).grid(
    row=0,
    column=0,
    padx=10,
    pady=8
)

entry_combo = ttk.Combobox(
    input_frame,
    values=cities,
    state="readonly",
    width=22
)

entry_combo.set(
    "Goa"
)

entry_combo.grid(
    row=0,
    column=1,
    padx=10,
    pady=8
)


# ============================================================
# DESTINATION
# ============================================================

tk.Label(
    input_frame,
    text="Destination:",
    font=("Arial", 11, "bold"),
    bg="#E3F2FD"
).grid(
    row=0,
    column=2,
    padx=10,
    pady=8
)

destination_combo = ttk.Combobox(
    input_frame,
    values=cities,
    state="readonly",
    width=22
)

destination_combo.set(
    "New York"
)

destination_combo.grid(
    row=0,
    column=3,
    padx=10,
    pady=8
)


# ============================================================
# MAIN BUTTON FRAME
# ============================================================

button_frame = tk.Frame(
    root_window,
    bg="#F5F7FF"
)

button_frame.pack(
    fill="x",
    padx=20,
    pady=5
)


# ============================================================
# MAIN BUTTONS - ROW 1
# ============================================================

tk.Button(
    button_frame,
    text="Generate Graph",
    command=generate_graph,
    bg="#1976D2",
    fg="white",
    font=("Arial", 10, "bold"),
    width=17,
    height=2,
    relief="flat"
).grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)


tk.Button(
    button_frame,
    text="View All Destinations",
    command=show_destinations,
    bg="#0097A7",
    fg="white",
    font=("Arial", 10, "bold"),
    width=19,
    height=2,
    relief="flat"
).grid(
    row=0,
    column=1,
    padx=5,
    pady=5
)


tk.Button(
    button_frame,
    text="Top Recommendations",
    command=show_recommendations,
    bg="#43A047",
    fg="white",
    font=("Arial", 10, "bold"),
    width=19,
    height=2,
    relief="flat"
).grid(
    row=0,
    column=2,
    padx=5,
    pady=5
)


tk.Button(
    button_frame,
    text="View BST",
    command=show_bst,
    bg="#7B1FA2",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    height=2,
    relief="flat"
).grid(
    row=0,
    column=3,
    padx=5,
    pady=5
)


tk.Button(
    button_frame,
    text="BFS",
    command=show_bfs,
    bg="#8E24AA",
    fg="white",
    font=("Arial", 10, "bold"),
    width=10,
    height=2,
    relief="flat"
).grid(
    row=0,
    column=4,
    padx=5,
    pady=5
)


tk.Button(
    button_frame,
    text="DFS",
    command=show_dfs,
    bg="#E91E63",
    fg="white",
    font=("Arial", 10, "bold"),
    width=10,
    height=2,
    relief="flat"
).grid(
    row=0,
    column=5,
    padx=5,
    pady=5
)


# ============================================================
# DATA ANALYSIS BUTTON
# ============================================================

analysis_frame = tk.Frame(
    root_window,
    bg="#F5F7FF"
)

analysis_frame.pack(
    fill="x",
    padx=20,
    pady=5
)

tk.Button(
    analysis_frame,
    text="📊  DATA ANALYSIS & PREPROCESSING",
    command=show_data_analysis,
    bg="#C2185B",
    fg="white",
    activebackground="#AD1457",
    activeforeground="white",
    font=("Arial", 12, "bold"),
    height=2,
    relief="flat"
).pack(
    fill="x"
)


# ============================================================
# PHASE 3 BUTTON
# ============================================================

phase3_frame = tk.Frame(
    root_window,
    bg="#7B1FA2",
    padx=5,
    pady=5
)

phase3_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

tk.Button(
    phase3_frame,
    text="🔎  PHASE 3: SEARCH & SORT",
    command=show_phase3,
    bg="#7B1FA2",
    fg="white",
    activebackground="#6A1B9A",
    activeforeground="white",
    font=("Arial", 13, "bold"),
    relief="flat",
    height=2
).pack(
    fill="x"
)

# ============================================================
# PHASE 4 BUTTON
# ============================================================

phase4_frame = tk.Frame(
    root_window,
    bg="#C2185B",
    padx=5,
    pady=5
)

phase4_frame.pack(
    fill="x",
    padx=20,
    pady=5
)

tk.Button(
    phase4_frame,
    text="🧠  PHASE 4: ALGORITHMIC PROBLEM SOLVING",
    command=show_phase4,
    bg="#C2185B",
    fg="white",
    activebackground="#AD1457",
    activeforeground="white",
    font=("Arial", 13, "bold"),
    relief="flat",
    height=2
).pack(
    fill="x"
)


# ============================================================
# OUTPUT SECTION
# ============================================================

output_frame = tk.LabelFrame(
    root_window,
    text=" OUTPUT ",
    font=("Arial", 13, "bold"),
    bg="#FFFFFF",
    fg="#1976D2",
    padx=10,
    pady=10
)

output_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


output_text = tk.Text(
    output_frame,
    font=("Consolas", 11),
    bg="#FAFAFA",
    fg="#222222",
    wrap="word"
)

output_text.pack(
    fill="both",
    expand=True
)


# ============================================================
# TEXT STYLES
# ============================================================

output_text.tag_config(
    "title",
    font=("Arial", 15, "bold"),
    foreground="#1976D2"
)


# ============================================================
# WELCOME MESSAGE
# ============================================================

output_text.insert(
    tk.END,
    "SMART TOURIST ITINERARY PLANNER\n",
    "title"
)

output_text.insert(
    tk.END,
    "\nWelcome to the Data Structures Visualization System!\n\n"
)

output_text.insert(
    tk.END,
    "Available Operations:\n\n"
)

output_text.insert(
    tk.END,
    "1. Dynamic Graph Generation\n"
)

output_text.insert(
    tk.END,
    "2. Shortest Path\n"
)

output_text.insert(
    tk.END,
    "3. Longest Path\n"
)

output_text.insert(
    tk.END,
    "4. Breadth First Search (BFS)\n"
)

output_text.insert(
    tk.END,
    "5. Depth First Search (DFS)\n"
)

output_text.insert(
    tk.END,
    "6. Binary Search Tree (BST)\n"
)

output_text.insert(
    tk.END,
    "7. Tourist Recommendations\n"
)

output_text.insert(
    tk.END,
    "8. Data Analysis & Preprocessing\n"
)

output_text.insert(
    tk.END,
    "9. Phase 3 - Searching and Sorting\n"
)

output_text.insert(
    tk.END,
    "\nClick the buttons above to explore the algorithms."
)


# ============================================================
# CLEAR BUTTON
# ============================================================

tk.Button(
    root_window,
    text="Clear Output",
    command=clear_output,
    bg="#455A64",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    height=2,
    relief="flat"
).pack(
    pady=(0, 15)
)


# ============================================================
# START APPLICATION
# ============================================================

root_window.mainloop()