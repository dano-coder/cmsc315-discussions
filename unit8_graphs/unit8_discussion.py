
"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Return an empty list if the starting node does not exist.
    if start not in graph:
        return []

    # Track departments that have already been visited.
    visited = {start}

    # A queue allows BFS to visit departments in FIFO order.
    queue = deque([start])

    # Store the order in which departments are visited.
    order = []

    while queue:

        # Remove the first department from the queue.
        node = queue.popleft()
        order.append(node)

        # Add unvisited neighbors for later exploration.
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores level by level, while DFS explores
    # individual paths before returning to other connections.
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Nodes represent departments within a medical EMR system.
    # Edges represent connections between departments that
    # share patient information.

    graph = {
        "Emergency": ["Radiology", "Laboratory"],
        "Radiology": ["Emergency", "Laboratory", "Inpatient"],
        "Laboratory": ["Emergency", "Radiology", "Pharmacy"],
        "Inpatient": ["Radiology", "Social Work"],
        "Pharmacy": ["Laboratory", "Social Work"],
        "Social Work": ["Inpatient", "Pharmacy"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    # Display each department and its connected departments.
    for node, neighbors in graph.items():
        print(node, ":", neighbors)

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Select Emergency as the starting department.
    start = "Emergency"

    # BFS visits immediate connections before moving
    # to departments that are further away.
    print("Starting department:", start)
    print("Original traversal:", bfs(graph, start))

    # Add Hospice as a new department in the EMR system.
    graph["Hospice"] = ["Social Work"]

    # Connect Social Work to Hospice in both directions.
    graph["Social Work"].append("Hospice")

    print("\n=== UPDATED GRAPH STRUCTURE ===")

    # Display the updated EMR graph.
    for node, neighbors in graph.items():
        print(node, ":", neighbors)

    # Perform BFS again to include the new department.
    print("\nUpdated traversal:", bfs(graph, start))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Search for a department that does not exist.
    print("\nEdge Case 1: Missing department")
    print("Starting department: Cardiology")
    print("Expected result: []")
    print("Actual result:", bfs(graph, "Cardiology"))

    # BFS returns an empty list because Cardiology
    # does not exist in the graph.
    print("Explanation: The department does not exist.")

    # Edge Case 2: Perform BFS on an empty EMR graph.
    print("\nEdge Case 2: Empty graph")

    empty_graph = {}

    print("Expected result: []")
    print("Actual result:", bfs(empty_graph, "Emergency"))

    # BFS returns an empty list because there are
    # no departments available to visit.
    print("Explanation: The graph contains no departments.")


if __name__ == "__main__":
    main()
