import tkinter as tk
from tkinter import messagebox
from stack import Stack
from queue import Queue
from binary_tree import BinaryTree, Node
from graph import Graph
import random

class App:
    def __init__(self, root):
        self.root = root
        root.title("Data Structures Visualizer")
        root.geometry("800x600")

        self.stack = Stack()
        self.queue = Queue()
        self.tree = BinaryTree()
        self.graph = Graph()

        self.create_main_menu()

    def create_main_menu(self):
        self.clear_frame()
        tk.Label(self.root, text="Choose a Data Structure:", font=("Arial", 16)).pack(pady=10)
        self.choice_var = tk.StringVar()
        self.choice_var.set("Stack")
        options = ["Stack", "Queue", "Binary Tree", "Graph"]
        tk.OptionMenu(self.root, self.choice_var, *options).pack(pady=10)
        tk.Button(self.root, text="Perform Operation", command=self.open_ds_frame).pack(pady=10)

    def clear_frame(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def open_ds_frame(self):
        choice = self.choice_var.get()
        self.clear_frame()
        if choice == "Stack":
            self.stack_frame()
        elif choice == "Queue":
            self.queue_frame()
        elif choice == "Binary Tree":
            self.tree_frame()
        elif choice == "Graph":
            self.graph_frame()
        tk.Button(self.root, text="Back", command=self.create_main_menu).pack(side="bottom", pady=10)

    # ---------------- Stack ----------------
    def stack_frame(self):
        tk.Label(self.root, text="Stack Operations", font=("Arial", 14)).pack(pady=5)
        self.stack_input = tk.Entry(self.root)
        self.stack_input.pack()
        tk.Button(self.root, text="Push", command=self.stack_push).pack(pady=2)
        tk.Button(self.root, text="Pop", command=self.stack_pop).pack(pady=2)
        tk.Button(self.root, text="Peek", command=self.stack_peek).pack(pady=2)
        tk.Button(self.root, text="Size", command=self.stack_size).pack(pady=2)
        self.stack_output = tk.Text(self.root, height=10)
        self.stack_output.pack()

    def stack_push(self):
        val = self.stack_input.get()
        if val:
            self.stack.push(val)
            self.stack_output.insert(tk.END, f"Pushed: {val}\n")

    def stack_pop(self):
        result = self.stack.pop()
        self.stack_output.insert(tk.END, f"Popped: {result}\n")

    def stack_peek(self):
        result = self.stack.peek()
        self.stack_output.insert(tk.END, f"Top: {result}\n")

    def stack_size(self):
        result = self.stack.size()
        self.stack_output.insert(tk.END, f"Size: {result}\n")

    # ---------------- Queue ----------------
    def queue_frame(self):
        tk.Label(self.root, text="Queue Operations", font=("Arial", 14)).pack(pady=5)
        self.queue_input = tk.Entry(self.root)
        self.queue_input.pack()
        tk.Button(self.root, text="Enqueue", command=self.queue_enqueue).pack(pady=2)
        tk.Button(self.root, text="Dequeue", command=self.queue_dequeue).pack(pady=2)
        tk.Button(self.root, text="Size", command=self.queue_size).pack(pady=2)
        self.queue_output = tk.Text(self.root, height=10)
        self.queue_output.pack()

    def queue_enqueue(self):
        val = self.queue_input.get()
        if val:
            self.queue.enqueue(val)
            self.queue_output.insert(tk.END, f"Enqueued: {val}\n")

    def queue_dequeue(self):
        result = self.queue.dequeue()
        self.queue_output.insert(tk.END, f"Dequeued: {result}\n")

    def queue_size(self):
        result = self.queue.size()
        self.queue_output.insert(tk.END, f"Size: {result}\n")

    # ---------------- Binary Tree ----------------
    def tree_frame(self):
        tk.Label(self.root, text="Binary Tree Operations", font=("Arial", 14)).pack(pady=5)
        self.tree_input = tk.Entry(self.root)
        self.tree_input.pack()
        tk.Button(self.root, text="Insert", command=self.tree_insert).pack(pady=2)
        tk.Button(self.root, text="Inorder Traversal", command=self.tree_inorder).pack(pady=2)
        self.tree_canvas = tk.Canvas(self.root, width=780, height=400, bg="white")
        self.tree_canvas.pack()
        self.tree_output = tk.Text(self.root, height=5)
        self.tree_output.pack()

    def tree_insert(self):
        val = self.tree_input.get()
        if val.isdigit():
            val = int(val)
            self.tree.insert(val)
            self.draw_tree()

    def tree_inorder(self):
        result = self.tree.inorder()
        self.tree_output.delete(1.0, tk.END)
        self.tree_output.insert(tk.END, "Inorder: " + " ".join(map(str, result)) + "\n")

    def draw_tree(self):
        self.tree_canvas.delete("all")
        if not self.tree.root:
            return
        width = 780
        self._draw_node(self.tree.root, width//2, 20, width//4)

    def _draw_node(self, node, x, y, dx):
        if node.left:
            self.tree_canvas.create_line(x, y, x-dx, y+50, fill="black")
            self._draw_node(node.left, x-dx, y+50, dx//2)
        if node.right:
            self.tree_canvas.create_line(x, y, x+dx, y+50, fill="black")
            self._draw_node(node.right, x+dx, y+50, dx//2)
        self.tree_canvas.create_oval(x-15, y-15, x+15, y+15, fill="lightblue")
        self.tree_canvas.create_text(x, y, text=str(node.value))

    # ---------------- Graph ----------------
    def graph_frame(self):
        tk.Label(self.root, text="Graph Operations", font=("Arial", 14)).pack(pady=5)
        self.graph_input1 = tk.Entry(self.root)
        self.graph_input1.pack()
        self.graph_input1.insert(0, "Vertex/Node")
        self.graph_input2 = tk.Entry(self.root)
        self.graph_input2.pack()
        self.graph_input2.insert(0, "Connect To (for edge)")
        tk.Button(self.root, text="Add Vertex", command=self.graph_add_vertex).pack(pady=2)
        tk.Button(self.root, text="Add Edge", command=self.graph_add_edge).pack(pady=2)
        tk.Button(self.root, text="Display Adjacency List", command=self.graph_display).pack(pady=2)
        self.graph_canvas = tk.Canvas(self.root, width=780, height=400, bg="white")
        self.graph_canvas.pack()
        self.graph_output = tk.Text(self.root, height=5)
        self.graph_output.pack()
        self.graph_positions = {}

    def graph_add_vertex(self):
        v = self.graph_input1.get()
        if v:
            self.graph.add_vertex(v)
            self.graph_positions[v] = (random.randint(50, 730), random.randint(50, 350))
            self.draw_graph()

    def graph_add_edge(self):
        v1 = self.graph_input1.get()
        v2 = self.graph_input2.get()
        if v1 and v2:
            self.graph.add_edge(v1, v2)
            self.draw_graph()

    def graph_display(self):
        self.graph_output.delete(1.0, tk.END)
        self.graph_output.insert(tk.END, str(self.graph.display()) + "\n")

    def draw_graph(self):
        self.graph_canvas.delete("all")
        for v1, v2_list in self.graph.adj_list.items():
            x1, y1 = self.graph_positions[v1]
            for v2 in v2_list:
                x2, y2 = self.graph_positions[v2]
                self.graph_canvas.create_line(x1, y1, x2, y2)
        for v, (x, y) in self.graph_positions.items():
            self.graph_canvas.create_oval(x-15, y-15, x+15, y+15, fill="lightgreen")
            self.graph_canvas.create_text(x, y, text=v)

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
