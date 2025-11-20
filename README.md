Data Structures Visualizer

An interactive Python GUI application to explore and manipulate common data structures: Stack, Queue, Binary Tree, and Graph. Designed for learning, algorithm practice, and showcasing coding skills for internships.

Features

Stack: push, pop, peek, check size

Queue: enqueue, dequeue, check size

Binary Tree: insert nodes, inorder traversal, visual tree with connecting lines

Graph: add vertices, add edges, display adjacency list

Interactive GUI using Tkinter with buttons and dropdown menus

Installation

Clone the repository:

git clone git@github.com:MalekKaroui/data-structures-visualizer.git
cd data-structures-visualizer


Create and activate a virtual environment (recommended):

python3 -m venv venv
source venv/bin/activate  # macOS / Linux
# venv\Scripts\activate   # Windows


Install dependencies:

pip install -r requirements.txt


Note: The project uses only tkinter which comes with Python, so no extra packages are needed unless you add optional features.

Usage

Run the application:

python3 app.py


In the GUI:

Select a data structure from the dropdown

Enter the required values in the input field

Click Perform Operation to see the action take effect

For Binary Tree, new nodes will appear visually with connecting black lines

Example Operations

Stack: push 5 → push 10 → pop → peek

Queue: enqueue 1 → enqueue 2 → dequeue

Binary Tree: insert 10 → insert 5 → insert 15 → inorder traversal shows 5 10 15

Graph: add vertices → add edges → display adjacency list

Author

Malek Karoui – Computer Science Student
GitHub