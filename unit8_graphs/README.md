
# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explored graph traversal using Breadth-First Search (BFS). I created a graph representing an Electronic Medical Record (EMR) system within a healthcare organization. Each node represented a medical department, while each edge represented a connection between departments that shared patient information.

## Learning Objectives

- Represented graphs using adjacency lists.
- Implemented BFS using Python.
- Used queues to manage graph traversal.
- Used a visited set to prevent repeated visits.
- Analyzed graph traversal behavior.

## Requirements

1. Created an undirected graph containing six medical departments.
2. Performed BFS traversal starting from the Emergency department.
3. Added Hospice as an additional node connected to Social Work.
4. Demonstrated edge cases involving a missing department and an empty graph.
5. Analyzed how BFS visited departments level by level.
6. Created a real-world graph example based on a medical EMR system.

## Graph Implementation

The original graph contained the following departments:

- Emergency
- Radiology
- Laboratory
- Inpatient
- Pharmacy
- Social Work

The graph was implemented using a Python dictionary containing adjacency lists. Each department was connected to other departments through bidirectional edges.

## BFS Traversal

I implemented BFS using deque from the Python collections module. The queue followed a first in, first out (FIFO) structure. A visited set prevented departments from being visited multiple times.

The original traversal order was:

Emergency, Radiology, Laboratory, Inpatient, Pharmacy, Social Work

After adding Hospice and connecting it to Social Work, the updated traversal order was:

Emergency, Radiology, Laboratory, Inpatient, Pharmacy, Social Work, Hospice

## Edge Cases

### Edge Case 1: Missing Department

I selected Cardiology as the starting department, which did not exist in the graph. The expected result was an empty list. The BFS function handled this scenario by checking whether the starting department existed before beginning traversal.

### Edge Case 2: Empty Graph

I created an empty dictionary and attempted to perform BFS starting from Emergency. The expected result was an empty list because no departments were available to visit.

## Discussion Board Reflection

This assignment helped me develop a better understanding of how graphs represented relationships between entities and how BFS navigated those relationships. I continued using a medical EMR system because healthcare departments provided a practical example of interconnected nodes. Implementing BFS also reinforced my understanding of queues, adjacency lists, dictionaries, and sets.

One challenge involved ensuring that departments were not visited repeatedly because the graph contained bidirectional connections. I addressed this by implementing a visited set that tracked departments as they were added to the queue. I also included a conditional statement to handle missing departments and empty graphs without generating errors.

BFS explored neighboring nodes before moving to deeper connections, while Depth-First Search (DFS) followed individual paths before backtracking. BFS would be useful in an EMR system when identifying connected departments through the fewest number of connections. DFS could be useful when investigating a specific chain of system dependencies or tracing connections between healthcare applications.

Both algorithms had advantages depending on the objective. BFS was more appropriate for identifying nearby connections, while DFS was better suited to exploring individual paths in greater depth.
