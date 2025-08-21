# 
import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
from tkinter import simpledialog
import matplotlib.pyplot as plt

class QuickSortVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Quick Sort Visualizer - First Element as Pivot")
        self.root.geometry("1000x700")
        
        # Variables
        self.array = []
        self.sorting = False
        self.speed = 0.5
        self.pivot_index = 0
        self.left_pointer = 0
        self.right_pointer = 0
        self.comparisons = 0
        self.swaps = 0
        self.step_mode = False
        self.paused = False
        self.partition_stack = []
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        # Control Frame
        control_frame = ttk.Frame(self.root)
        control_frame.pack(pady=10)
        
        # Array Size
        ttk.Label(control_frame, text="Array Size:").grid(row=0, column=0, padx=5)
        self.size_entry = ttk.Entry(control_frame, width=10)
        self.size_entry.grid(row=0, column=1, padx=5)
        self.size_entry.insert(0, "10")
        
        # Speed Scale
        ttk.Label(control_frame, text="Speed:").grid(row=0, column=2, padx=5)
        self.speed_scale = ttk.Scale(control_frame, from_=0.1, to=2, value=0.5, 
                                    command=lambda v: setattr(self, 'speed', float(v)))
        self.speed_scale.grid(row=0, column=3, padx=5)
        
        # Array Type
        ttk.Label(control_frame, text="Array Type:").grid(row=0, column=4, padx=5)
        self.array_type = ttk.Combobox(control_frame, 
                                        values=["Random", "Sorted", "Reversed", "Custom"])
        self.array_type.grid(row=0, column=5, padx=5)
        self.array_type.current(0)
        
        # Custom Array Entry
        ttk.Label(control_frame, text="Custom Array:").grid(row=1, column=0, padx=5)
        self.custom_entry = ttk.Entry(control_frame, width=30)
        self.custom_entry.grid(row=1, column=1, columnspan=3, padx=5)
        self.custom_entry.insert(0, "40,20,10,30,7,50,60,80,100")
        
        # Buttons
        ttk.Button(control_frame, text="Generate Array", command=self.generate_array).grid(row=1, column=4, padx=5)
        ttk.Button(control_frame, text="Start Sorting", command=self.start_sorting).grid(row=1, column=5, padx=5)
        ttk.Button(control_frame, text="Step", command=self.step).grid(row=1, column=6, padx=5)
        ttk.Button(control_frame, text="Pause/Resume", command=self.toggle_pause).grid(row=1, column=7, padx=5)
        ttk.Button(control_frame, text="Reset", command=self.reset).grid(row=1, column=8, padx=5)
        
        # Stats Frame
        stats_frame = ttk.Frame(self.root)
        stats_frame.pack(pady=10)
        
        ttk.Label(stats_frame, text="Comparisons:").grid(row=0, column=0, padx=5)
        self.comparisons_label = ttk.Label(stats_frame, text="0")
        self.comparisons_label.grid(row=0, column=1, padx=5)
        
        ttk.Label(stats_frame, text="Swaps:").grid(row=0, column=2, padx=5)
        self.swaps_label = ttk.Label(stats_frame, text="0")
        self.swaps_label.grid(row=0, column=3, padx=5)
        
        ttk.Label(stats_frame, text="Time:").grid(row=0, column=4, padx=5)
        self.time_label = ttk.Label(stats_frame, text="0.00s")
        self.time_label.grid(row=0, column=5, padx=5)
        
        # Explanation Frame
        explanation_frame = ttk.Frame(self.root)
        explanation_frame.pack(pady=5)
        
        self.explanation_label = ttk.Label(explanation_frame, text="Ready to sort", wraplength=900)
        self.explanation_label.pack()
        
        # Canvas for visualization
        self.canvas = tk.Canvas(self.root, width=950, height=400, bg="white")
        self.canvas.pack(pady=10)
        
        # Time Complexity Info
        ttk.Label(self.root, text="Quick Sort Time Complexity (using first element as pivot):", font=('Helvetica', 10, 'bold')).pack()
        ttk.Label(self.root, text="Best Case: O(n log n) - When the pivot divides the array into two nearly equal parts").pack()
        ttk.Label(self.root, text="Average Case: O(n log n)").pack()
        ttk.Label(self.root, text="Worst Case: O(n²) - When the array is already sorted or reverse sorted").pack()

        # Add "Compare Performance" Button
        ttk.Button(self.root, text="Compare Performance", command=self.compare_performance).pack(pady=10)
        
    def generate_array(self):
        if self.sorting:
            return
            
        array_type = self.array_type.get()
        size = self.size_entry.get()
        
        try:
            size = int(size)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid array size")
            return
            
        if array_type == "Custom":
            custom_str = self.custom_entry.get()
            try:
                self.array = [int(x.strip()) for x in custom_str.split(",")]
            except ValueError:
                messagebox.showerror("Error", "Invalid custom array format")
                return
        elif array_type == "Random":
            self.array = [random.randint(1, 100) for _ in range(size)]
        elif array_type == "Sorted":
            self.array = sorted([random.randint(1, 100) for _ in range(size)])
        elif array_type == "Reversed":
            self.array = sorted([random.randint(1, 100) for _ in range(size)], reverse=True)
            
        self.reset_stats()
        self.draw_array()
        self.update_explanation("Array generated. Click 'Start Sorting' to begin.")
        
    def draw_array(self, pivot=None, left=None, right=None, partition=None, highlight=None):
        self.canvas.delete("all")
        width = 950
        height = 400
        bar_width = width / len(self.array)
        max_val = max(self.array) if self.array else 1
        
        for i, val in enumerate(self.array):
            # Calculate coordinates
            x0 = i * bar_width
            y0 = height - (val / max_val) * (height - 20)
            x1 = (i + 1) * bar_width
            y1 = height
            
            # Determine color
            if pivot is not None and i == pivot:
                color = "red"  # Pivot
            elif left is not None and i == left:
                color = "blue"  # Left pointer
            elif right is not None and i == right:
                color = "green"  # Right pointer
            elif highlight is not None and i == highlight:
                color = "orange"  # Highlighted element
            else:
                color = "skyblue"  # Regular element
                
            # Draw the bar
            self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black")
            
            # Draw the value
            if bar_width > 30:  # Only show text if bars are wide enough
                self.canvas.create_text(x0 + bar_width/2, y0 - 10, text=str(val))
                
        self.root.update()
        
    def reset_stats(self):
        self.comparisons = 0
        self.swaps = 0
        self.update_stats()
        
    def update_stats(self):
        self.comparisons_label.config(text=str(self.comparisons))
        self.swaps_label.config(text=str(self.swaps))
        
    def update_explanation(self, text):
        self.explanation_label.config(text=text)
        
    def reset(self):
        self.sorting = False
        self.array = []
        self.canvas.delete("all")
        self.reset_stats()
        self.time_label.config(text="0.00s")
        self.update_explanation("Ready to sort")
        self.partition_stack = []
        
    def toggle_pause(self):
        if not self.sorting:
            return
        self.paused = not self.paused
        if not self.paused:
            self.continue_sorting()
            
    def step(self):
        if not self.sorting:
            return
        self.step_mode = True
        self.paused = False
        self.continue_sorting()
        
    def continue_sorting(self):
        if self.partition_stack and not self.paused:
            low, high = self.partition_stack.pop()
            self.do_quick_sort(low, high)
            
    def start_sorting(self):
        if not self.array:
            messagebox.showerror("Error", "Please generate an array first")
            return
            
        if self.sorting:
            return
            
        self.sorting = True
        self.reset_stats()
        self.start_time = time.time()
        self.partition_stack = [(0, len(self.array)-1)]
        self.update_explanation("Starting quicksort. Initial pivot is the first element (red).")
        
        # Start the sorting
        self.continue_sorting()
        
    def do_quick_sort(self, low, high):
        if low < high and self.sorting:
            # Partition the array
            pivot_idx = self.partition(low, high)
            
            # Update time
            elapsed = time.time() - self.start_time
            self.time_label.config(text=f"{elapsed:.2f}s")
            
            # Push right partition first (so left is processed next)
            self.partition_stack.append((pivot_idx + 1, high))
            self.partition_stack.append((low, pivot_idx - 1))
            
            # If in step mode, pause after each partition
            if self.step_mode:
                self.step_mode = False
                self.paused = True
        elif self.sorting and not self.partition_stack:
            # Sorting completed
            self.sorting = False
            self.draw_array()
            elapsed = time.time() - self.start_time
            self.time_label.config(text=f"{elapsed:.2f}s")
            self.update_explanation(f"Sorting completed in {elapsed:.2f} seconds\n"
                                  f"Comparisons: {self.comparisons}\n"
                                  f"Swaps: {self.swaps}")
        
    def partition(self, low, high):
        # Choose first element as pivot (as requested)
        pivot = self.array[low]
        self.pivot_index = low
        left = low + 1
        right = high
        
        self.update_explanation(f"Partitioning from index {low} to {high}. Pivot is {pivot} (red).\n"
                              f"Left pointer (blue) starts at {left}, right pointer (green) at {right}.")
        self.draw_array(pivot=low, left=left, right=right)
        time.sleep(self.speed)
        
        while True:
            # Move left pointer to the right
            while left <= right and self.array[left] <= pivot:
                self.comparisons += 1
                self.update_explanation(f"Element at left pointer ({self.array[left]}) <= pivot ({pivot}). Moving left pointer right.")
                self.draw_array(pivot=low, left=left, right=right, highlight=left)
                time.sleep(self.speed)
                left += 1
                if left <= right:
                    self.draw_array(pivot=low, left=left, right=right)
                    time.sleep(self.speed)
            
            # Move right pointer to the left
            while left <= right and self.array[right] > pivot:
                self.comparisons += 1
                self.update_explanation(f"Element at right pointer ({self.array[right]}) > pivot ({pivot}). Moving right pointer left.")
                self.draw_array(pivot=low, left=left, right=right, highlight=right)
                time.sleep(self.speed)
                right -= 1
                if left <= right:
                    self.draw_array(pivot=low, left=left, right=right)
                    time.sleep(self.speed)
            
            if left <= right:
                # Swap elements at left and right pointers
                self.array[left], self.array[right] = self.array[right], self.array[left]
                self.swaps += 1
                self.update_explanation(f"Swapping {self.array[right]} and {self.array[left]}. Left pointer now {left+1}, right pointer now {right-1}.")
                self.draw_array(pivot=low, left=left, right=right)
                time.sleep(self.speed)
                left += 1
                right -= 1
                if left <= right:
                    self.draw_array(pivot=low, left=left, right=right)
                    time.sleep(self.speed)
            else:
                break
        
        # Swap pivot with element at right pointer
        self.array[low], self.array[right] = self.array[right], self.array[low]
        self.swaps += 1
        self.update_explanation(f"Final swap: moving pivot ({pivot}) to its correct position at index {right}.")
        self.draw_array(pivot=right, left=left, right=right)
        time.sleep(self.speed)
        
        return right

    def compare_performance(self):
        """Display a performance comparison graph for Quick Sort."""
        array_sizes = [10, 50, 100, 200, 500, 1000]
        random_times = []
        sorted_times = []
        reversed_times = []

        for size in array_sizes:
            # Generate random, sorted, and reversed arrays
            random_array = [random.randint(1, 100) for _ in range(size)]
            sorted_array = sorted(random_array)
            reversed_array = sorted(random_array, reverse=True)

            # Measure time for random array
            start_time = time.time()
            self.quick_sort(random_array, 0, len(random_array) - 1)
            random_times.append(time.time() - start_time)

            # Measure time for sorted array
            start_time = time.time()
            self.quick_sort(sorted_array, 0, len(sorted_array) - 1)
            sorted_times.append(time.time() - start_time)

            # Measure time for reversed array
            start_time = time.time()
            self.quick_sort(reversed_array, 0, len(reversed_array) - 1)
            reversed_times.append(time.time() - start_time)

        # Plot the results
        plt.figure(figsize=(10, 6))
        plt.plot(array_sizes, random_times, label="Random", marker='o')
        plt.plot(array_sizes, sorted_times, label="Sorted", marker='o')
        plt.plot(array_sizes, reversed_times, label="Reversed", marker='o')
        plt.title("Quick Sort Performance Comparison")
        plt.xlabel("Array Size")
        plt.ylabel("Time (seconds)")
        plt.legend()
        plt.grid(True)
        plt.show()

    def quick_sort(self, array, low, high):
        """Quick Sort implementation for performance comparison."""
        if low < high:
            pivot_idx = self.partition_for_comparison(array, low, high)
            self.quick_sort(array, low, pivot_idx - 1)
            self.quick_sort(array, pivot_idx + 1, high)

    def partition_for_comparison(self, array, low, high):
        """Partition logic for performance comparison."""
        pivot = array[low]
        left = low + 1
        right = high

        while True:
            while left <= right and array[left] <= pivot:
                left += 1
            while left <= right and array[right] > pivot:
                right -= 1
            if left <= right:
                array[left], array[right] = array[right], array[left]
            else:
                break

        array[low], array[right] = array[right], array[low]
        return right

if __name__ == "__main__":
    root = tk.Tk()
    app = QuickSortVisualizer(root)
    root.mainloop()