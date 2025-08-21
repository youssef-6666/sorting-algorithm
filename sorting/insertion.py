import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class InsertionSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Insertion Sort Visualizer")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f8ff")  # Light blue background
        
        # Variables
        self.array = []
        self.sorting = False
        self.auto_sort = False
        self.speed = 100  # ms delay between steps
        self.current_step = 0
        self.steps = []
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Control Frame
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.grid(row=0, column=0, sticky="ew")
        
        # Array Size
        ttk.Label(control_frame, text="Array Size:", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5)
        self.size_entry = ttk.Entry(control_frame, width=10)
        self.size_entry.grid(row=0, column=1, padx=5)
        self.size_entry.insert(0, "10")
        
        # Array Type
        ttk.Label(control_frame, text="Array Type:", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5)
        self.array_type = ttk.Combobox(control_frame, values=["Random", "Sorted", "Reversed", "Custom"])
        self.array_type.grid(row=0, column=3, padx=5)
        self.array_type.current(0)
        
        # Custom Array Entry
        ttk.Label(control_frame, text="Custom Array:", font=("Arial", 10, "bold")).grid(row=0, column=4, padx=5)
        self.custom_entry = ttk.Entry(control_frame, width=20)
        self.custom_entry.grid(row=0, column=5, padx=5)
        self.custom_entry.insert(0, "5,3,8,1,2,7,9,4,6,10")
        
        # Speed Control
        ttk.Label(control_frame, text="Speed (ms):", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=5)
        self.speed_scale = ttk.Scale(control_frame, from_=10, to=500, value=100, command=self.update_speed)
        self.speed_scale.grid(row=1, column=1, columnspan=2, padx=5, sticky="ew")
        
        # Buttons
        ttk.Button(control_frame, text="Generate Array", command=self.generate_array).grid(row=1, column=3, padx=5)
        ttk.Button(control_frame, text="Auto Sort", command=self.start_auto_sort).grid(row=1, column=4, padx=5)
        ttk.Button(control_frame, text="Next Step", command=self.next_step).grid(row=1, column=5, padx=5)
        ttk.Button(control_frame, text="Reset", command=self.reset).grid(row=1, column=6, padx=5)
        ttk.Button(control_frame, text="Compare Performance", command=self.compare_performance).grid(row=1, column=7, padx=5)
        
        # Canvas Title
        ttk.Label(self.root, text="Array Visualization", font=("Arial", 12, "bold"), background="#f0f8ff").grid(row=1, column=0, pady=(10, 0))
        
        # Canvas for visualization
        self.canvas = tk.Canvas(self.root, width=800, height=400, bg="white", highlightthickness=1, highlightbackground="black")
        self.canvas.grid(row=2, column=0, padx=10, pady=10)
        
        # Info Frame
        info_frame = ttk.Frame(self.root, padding="10")
        info_frame.grid(row=3, column=0, sticky="ew")
        
        # Time Complexity Info
        ttk.Label(info_frame, text="Time Complexity:", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky="w")
        ttk.Label(info_frame, text="Best Case: O(n) - When array is already sorted").grid(row=1, column=0, sticky="w")
        ttk.Label(info_frame, text="Worst Case: O(n²) - When array is reverse sorted").grid(row=2, column=0, sticky="w")
        ttk.Label(info_frame, text="Average Case: O(n²)").grid(row=3, column=0, sticky="w")
        
        # Progress Bar
        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=800, mode="determinate")
        self.progress.grid(row=4, column=0, pady=10)
        
        # Status Bar
        self.status = ttk.Label(self.root, text="Ready", relief=tk.SUNKEN, anchor=tk.W, background="#e6f7ff")
        self.status.grid(row=5, column=0, sticky="ew")
        
    def update_speed(self, value):
        self.speed = int(float(value))
        
    def generate_array(self):
        if self.sorting:
            return
            
        size = int(self.size_entry.get())
        array_type = self.array_type.get()
        
        if array_type == "Random":
            self.array = [random.randint(1, 100) for _ in range(size)]
        elif array_type == "Sorted":
            self.array = sorted([random.randint(1, 100) for _ in range(size)])
        elif array_type == "Reversed":
            self.array = sorted([random.randint(1, 100) for _ in range(size)], reverse=True)
        elif array_type == "Custom":
            try:
                self.array = [int(x.strip()) for x in self.custom_entry.get().split(",")]
            except:
                messagebox.showerror("Error", "Invalid custom array format")
                return
        
        self.current_step = 0
        self.steps = []
        self.generate_insertion_sort_steps()
        self.draw_array()
        self.status.config(text=f"Generated {len(self.array)} elements ({array_type}) - Ready to sort")
        self.progress["value"] = 0
        
    def draw_array(self, highlight=None, compare=None):
        self.canvas.delete("all")
        width = 800
        height = 400
        n = len(self.array)
        if n == 0:
            return
            
        bar_width = width / n
        max_val = max(self.array) if self.array else 1
        scale = height / max_val
        
        for i in range(n):
            x0 = i * bar_width
            y0 = height
            x1 = (i + 1) * bar_width
            y1 = height - self.array[i] * scale
            
            color = "sky blue"
            if highlight is not None and i == highlight:
                color = "green"
            elif compare is not None and i in compare:
                color = "red"
                
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black")
            self.canvas.create_text((x0 + x1)/2, y1 - 10, text=str(self.array[i]), font=("Arial", 10), fill="black")
            
    def start_auto_sort(self):
        if not self.array or self.sorting:
            return
            
        self.auto_sort = True
        self.sorting = True
        self.status.config(text="Auto Sorting...")
        self.animate_sort()
        
    def next_step(self):
        if not self.array or self.sorting and self.auto_sort:
            return
            
        if self.current_step == 0 and not self.steps:
            self.generate_insertion_sort_steps()
            self.sorting = True
            
        if self.current_step < len(self.steps):
            arr, highlight, compare = self.steps[self.current_step]
            self.array = arr.copy()
            
            if compare is not None:
                self.draw_array(highlight, [compare, compare+1])
            else:
                self.draw_array(highlight)
                
            self.current_step += 1
            self.status.config(text=f"Step {self.current_step} of {len(self.steps)}")
            self.progress["value"] = (self.current_step / len(self.steps)) * 100
            
            if self.current_step == len(self.steps):
                self.sorting = False
                self.status.config(text=f"Sorting completed in {len(self.steps)} steps")
                self.progress["value"] = 100
        else:
            self.sorting = False
            self.status.config(text=f"Sorting completed in {len(self.steps)} steps")
            self.progress["value"] = 100
        
    def generate_insertion_sort_steps(self):
        arr = self.array.copy()
        n = len(arr)
        self.steps.append((arr.copy(), None, None))  # Initial state
        
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            
            # Highlight the current element being inserted
            self.steps.append((arr.copy(), i, None))
            
            while j >= 0 and arr[j] > key:
                # Show comparison
                self.steps.append((arr.copy(), i, j))
                
                arr[j + 1] = arr[j]
                self.steps.append((arr.copy(), i, j))
                j -= 1
                
            arr[j + 1] = key
            self.steps.append((arr.copy(), i, None))
            
        # Final sorted array
        self.steps.append((arr.copy(), None, None))
        
    def animate_sort(self):
        if self.current_step < len(self.steps) and self.auto_sort:
            arr, highlight, compare = self.steps[self.current_step]
            self.array = arr.copy()
            
            if compare is not None:
                self.draw_array(highlight, [compare, compare+1])
            else:
                self.draw_array(highlight)
                
            self.current_step += 1
            self.status.config(text=f"Step {self.current_step} of {len(self.steps)}")
            self.progress["value"] = (self.current_step / len(self.steps)) * 100
            self.root.after(self.speed, self.animate_sort)
        elif self.current_step == len(self.steps):
            self.sorting = False
            self.auto_sort = False
            self.status.config(text=f"Sorting completed in {len(self.steps)} steps")
            self.progress["value"] = 100
            
    def reset(self):
        self.sorting = False
        self.auto_sort = False
        self.array = []
        self.steps = []
        self.current_step = 0
        self.canvas.delete("all")
        self.status.config(text="Ready")
        self.progress["value"] = 0
        
    def compare_performance(self):
        sizes = [10, 100, 500, 1000]
        array_types = ["Random", "Sorted", "Reversed"]
        
        results = {atype: [] for atype in array_types}
        
        for size in sizes:
            for atype in array_types:
                # Generate array
                if atype == "Random":
                    arr = [random.randint(1, 10000) for _ in range(size)]
                elif atype == "Sorted":
                    arr = sorted([random.randint(1, 10000) for _ in range(size)])
                elif atype == "Reversed":
                    arr = sorted([random.randint(1, 10000) for _ in range(size)], reverse=True)
                
                # Measure time
                start_time = time.time()
                self.insertion_sort(arr.copy())
                elapsed = time.time() - start_time
                
                results[atype].append(elapsed)
                
        # Plot results
        fig, ax = plt.subplots(figsize=(8, 5))
        for atype in array_types:
            ax.plot(sizes, results[atype], label=atype)
            
        ax.set_xlabel("Array Size")
        ax.set_ylabel("Time (seconds)")
        ax.set_title("Insertion Sort Performance Comparison")
        ax.legend()
        ax.grid(True)
        
        # Display in Tkinter window
        top = tk.Toplevel(self.root)
        top.title("Performance Comparison")
        
        canvas = FigureCanvasTkAgg(fig, master=top)
        canvas.draw()
        canvas.get_tk_widget().pack()
        
        # Add complexity information
        info = """
        Time Complexity Analysis:
        
        Best Case (Sorted array): O(n)
            - Only needs to make one comparison per element
        
        Worst Case (Reverse sorted array): O(n²)
            - Each element needs to be compared with all previous elements
        
        Average Case: O(n²)
            - On average, each element needs to be compared with half of the previous elements
        """
        
        ttk.Label(top, text=info, justify=tk.LEFT).pack(pady=10)
        
    def insertion_sort(self, arr):
        n = len(arr)
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr

if __name__ == "__main__":
    root = tk.Tk()
    app = InsertionSortVisualizer(root)
    root.mainloop()