import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class MergeSortVisualization:
    def __init__(self, root):
        self.root = root
        self.root.title("Merge Sort Visualization")
        self.root.geometry("1200x900")
        
        # Configure styles
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        self.style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        self.style.configure('TButton', font=('Arial', 10))
        
        # Create main containers
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        self.title_label = ttk.Label(
            self.main_frame, 
            text="Merge Sort Step-by-Step Visualization",
            style='Title.TLabel'
        )
        self.title_label.pack(pady=(0, 15))
        
        # Array configuration
        self.array_frame = ttk.LabelFrame(self.main_frame, text="Array Configuration")
        self.array_frame.pack(fill=tk.X, pady=5)
        
        # Array input section
        self.input_frame = ttk.Frame(self.array_frame)
        self.input_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(self.input_frame, text="Array Elements (comma separated):").pack(side=tk.LEFT, padx=5)
        self.array_entry = ttk.Entry(self.input_frame, width=40)
        self.array_entry.pack(side=tk.LEFT, padx=5)
        self.array_entry.insert(0, "7,2,9,4,3,8,6,1")
        
        # Array type selection
        self.type_frame = ttk.Frame(self.array_frame)
        self.type_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(self.type_frame, text="Or choose array type:").pack(side=tk.LEFT, padx=5)
        self.array_type = tk.StringVar(value="custom")
        array_types = ["Random", "Sorted", "Reversed"]
        self.array_type_menu = ttk.OptionMenu(
            self.type_frame, 
            self.array_type, 
            "Random", 
            *array_types
        )
        self.array_type_menu.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(self.type_frame, text="Size:").pack(side=tk.LEFT, padx=5)
        self.size_entry = ttk.Entry(self.type_frame, width=5)
        self.size_entry.pack(side=tk.LEFT, padx=5)
        self.size_entry.insert(0, "8")
        
        # Buttons
        self.button_frame = ttk.Frame(self.main_frame)
        self.button_frame.pack(fill=tk.X, pady=10)
        
        self.generate_btn = ttk.Button(
            self.button_frame, 
            text="Generate Array", 
            command=self.generate_array
        )
        self.generate_btn.pack(side=tk.LEFT, padx=5)
        
        self.sort_btn = ttk.Button(
            self.button_frame, 
            text="Start Merge Sort", 
            command=self.start_merge_sort
        )
        self.sort_btn.pack(side=tk.LEFT, padx=5)
        
        self.step_btn = ttk.Button(
            self.button_frame, 
            text="Next Step", 
            command=self.next_step,
            state=tk.DISABLED
        )
        self.step_btn.pack(side=tk.LEFT, padx=5)
        
        self.complexity_btn = ttk.Button(
            self.button_frame, 
            text="Analyze Complexity", 
            command=self.show_complexity
        )
        self.complexity_btn.pack(side=tk.LEFT, padx=5)
        
        self.reset_btn = ttk.Button(
            self.button_frame, 
            text="Reset", 
            command=self.reset
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # Add the "Compare Performance" button
        self.compare_btn = ttk.Button(
            self.button_frame,
            text="Compare Performance",
            command=self.compare_performance
        )
        self.compare_btn.pack(side=tk.LEFT, padx=5)
        
        # Visualization area
        self.vis_frame = ttk.LabelFrame(self.main_frame, text="Merge Sort Visualization")
        self.vis_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.canvas_frame = ttk.Frame(self.vis_frame)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        # Information panels
        self.info_panel = ttk.PanedWindow(self.main_frame, orient=tk.VERTICAL)
        self.info_panel.pack(fill=tk.X, pady=5)
        
        # Current Step Information
        self.step_frame = ttk.LabelFrame(self.info_panel, text="Current Step Information")
        self.info_panel.add(self.step_frame)
        
        self.step_text = tk.Text(
            self.step_frame, 
            height=4, 
            wrap=tk.WORD, 
            font=('Arial', 9)
        )
        self.step_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.step_text.insert(tk.END, "Enter array values or choose array type, then click 'Generate Array'.")
        self.step_text.config(state=tk.DISABLED)
        
        # Algorithm Information
        self.algo_frame = ttk.LabelFrame(self.info_panel, text="Merge Sort Algorithm Information")
        self.info_panel.add(self.algo_frame)
        
        # Add a scrollbar for the text widget
        self.algo_scrollbar = ttk.Scrollbar(self.algo_frame, orient=tk.VERTICAL)
        self.algo_text = tk.Text(
            self.algo_frame,
            height=11,
            wrap=tk.WORD,
            font=('Arial', 9),
            yscrollcommand=self.algo_scrollbar.set
        )
        self.algo_scrollbar.config(command=self.algo_text.yview)
        self.algo_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.algo_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Add merge sort information
        merge_sort_info = (
            "Merge Sort Algorithm:\n"
            "- Divide-and-conquer algorithm\n"
            "- Recursively divides array into halves until single elements\n"
            "- Merges sorted halves back together in correct order\n\n"
            "Time Complexity:\n"
            "- Best Case: O(n log n)\n"
            "- Worst Case: O(n log n)\n"
            "- Average Case: O(n log n)\n\n"
            "Space Complexity: O(n)\n\n"
            "Properties:\n"
            "- Stable sort\n"
            "- Not in-place\n"
            "- Good for large datasets"
        )
        self.algo_text.insert(tk.END, merge_sort_info)
        self.algo_text.config(state=tk.DISABLED)
        
        # Initialize variables
        self.array = []
        self.fig = None
        self.canvas = None
        self.merge_steps = []
        self.current_step = 0
        self.sorting = False
        self.start_time = 0
    
    def generate_array(self):
        try:
            # First try to use manually entered array
            manual_input = self.array_entry.get().strip()
            if manual_input:
                elements = manual_input.split(',')
                self.array = [int(x.strip()) for x in elements if x.strip()]
                if len(self.array) == 0:
                    raise ValueError("Please enter at least one number")
            else:
                # If no manual input, use the selected array type
                size = int(self.size_entry.get())
                if size <= 0:
                    raise ValueError("Size must be positive")
                if size > 50:
                    if not messagebox.askyesno("Confirm", 
                        "Large arrays may be hard to visualize. Continue?"):
                        return
                
                array_type = self.array_type.get().lower()
                
                if array_type == "random":
                    self.array = random.sample(range(1, size*10), size)
                elif array_type == "sorted":
                    self.array = list(range(1, size+1))
                elif array_type == "reversed":
                    self.array = list(range(size, 0, -1))
            
            self.reset_sort()
            self.visualize_array()
            
        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid input: {str(e)}")
    
    def visualize_array(self, step_info=None):
        if not self.array:
            return
            
        # Clear previous visualization
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
        
        self.fig, ax = plt.subplots(figsize=(12, 6))
        
        # Calculate bar positions and widths based on the step information
        if step_info and 'parts' in step_info:
            parts = step_info['parts']
            colors = step_info.get('colors', ['skyblue']*len(self.array))
            annotations = step_info.get('annotations', ['']*len(self.array))
            
            current_pos = 0
            for i, part in enumerate(parts):
                # Add divider lines between parts
                if i > 0:
                    ax.axvline(current_pos - 0.5, color='gray', linestyle='--', linewidth=1)
                
                # Plot this part of the array
                bars = ax.bar(
                    range(current_pos, current_pos + len(part)),
                    part,
                    color=colors[current_pos:current_pos+len(part)],
                    width=0.8
                )
                
                # Add annotations
                for j, val in enumerate(part):
                    ax.text(
                        current_pos + j,
                        val + 0.2,
                        annotations[current_pos + j],
                        ha='center',
                        va='bottom'
                    )
                
                current_pos += len(part)
        else:
            # Default visualization when no step info
            bars = ax.bar(range(len(self.array)), self.array, color='skyblue', width=0.8)
            for i, val in enumerate(self.array):
                ax.text(i, val + 0.2, str(val), ha='center', va='bottom')
        
        ax.set_title("Merge Sort Process")
        ax.set_xlabel("Index")
        ax.set_ylabel("Value")
        ax.set_xticks(range(len(self.array)))
        ax.set_ylim(0, max(self.array) + 2)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.canvas_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def start_merge_sort(self):
        if not self.array:
            messagebox.showwarning("Warning", "Please generate an array first.")
            return
            
        self.merge_steps = []
        self.current_step = 0
        self.sorting = True
        self.step_btn.config(state=tk.NORMAL)
        self.start_time = time.time()
        
        # Generate all merge sort steps
        self.generate_merge_steps(self.array.copy())
        
        # Show first step
        self.show_step()
    
    def generate_merge_steps(self, arr, level=0, parent_parts=None):
        if len(arr) > 1:
            mid = len(arr) // 2
            left = arr[:mid]
            right = arr[mid:]
            
            # Record the split
            parts = [left, right]
            colors = ['lightblue']*len(left) + ['lightgreen']*len(right)
            annotations = [str(x) for x in left + right]
            
            self.merge_steps.append({
                'type': 'split',
                'level': level,
                'array': arr.copy(),
                'parts': parts,
                'colors': colors,
                'annotations': annotations,
                'message': f"Splitting: {arr} into {left} and {right}"
            })
            
            # Process left and right
            left = self.generate_merge_steps(left, level+1, parts)
            right = self.generate_merge_steps(right, level+1, parts)
            
            # Merge the sorted halves
            merged = self.merge(left, right)
            
            # Record the merge
            self.merge_steps.append({
                'type': 'merge',
                'level': level,
                'array': merged.copy(),
                'parts': [merged],
                'colors': ['skyblue']*len(merged),
                'annotations': [str(x) for x in merged],
                'message': f"Merging: {left} and {right} into {merged}"
            })
            
            return merged
        else:
            # Base case - single element
            self.merge_steps.append({
                'type': 'base',
                'level': level,
                'array': arr.copy(),
                'parts': [arr],
                'colors': ['lightyellow'],
                'annotations': [str(x) for x in arr],
                'message': f"Base case: {arr} (single element)"
            })
            return arr
    
    def merge(self, left, right):
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        
        return result
    
    def show_step(self):
        if self.current_step < len(self.merge_steps):
            step = self.merge_steps[self.current_step]
            self.visualize_array(step)
            
            # Update step text
            self.step_text.config(state=tk.NORMAL)
            self.step_text.delete(1.0, tk.END)
            
            step_type = step['type'].capitalize()
            indent = "  " * step['level']
            elapsed = time.time() - self.start_time
            self.step_text.insert(tk.END, f"{indent}{step_type} Step: {step['message']}\n\n")
            self.step_text.insert(tk.END, f"Step {self.current_step+1} of {len(self.merge_steps)}")
            self.step_text.insert(tk.END, f" | Time elapsed: {elapsed:.2f}s")
            self.step_text.config(state=tk.DISABLED)
            
            # Update step counter
            self.current_step += 1
            
            # Disable next button if we've reached the end
            if self.current_step >= len(self.merge_steps):
                self.step_btn.config(state=tk.DISABLED)
                self.step_text.config(state=tk.NORMAL)
                total_time = time.time() - self.start_time
                self.step_text.insert(tk.END, f"\n\nMerge Sort Complete! Total time: {total_time:.2f}s")
                self.step_text.config(state=tk.DISABLED)
                self.sorting = False
    
    def next_step(self):
        if self.sorting:
            self.show_step()
    
    def show_complexity(self):
        complexity_window = tk.Toplevel(self.root)
        complexity_window.title("Merge Sort Complexity Analysis")
        complexity_window.geometry("500x300")
        
        # Make the window resizable
        complexity_window.resizable(True, True)
        
        # Create a frame for the content
        content_frame = ttk.Frame(complexity_window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(
            content_frame, 
            text="Analyze Complexity", 
            font=('Arial', 14, 'bold')
        )
        title_label.pack(pady=(0, 10))
        
        # Algorithm name
        algo_label = ttk.Label(
            content_frame, 
            text="Algorithm: Merge Sort", 
            font=('Arial', 12)
        )
        algo_label.pack(anchor=tk.W)
        
        # Complexity information
        complexity_text = tk.Text(
            content_frame,
            wrap=tk.WORD,
            font=('Arial', 11),
            height=8,
            padx=10,
            pady=10
        )
        complexity_text.pack(fill=tk.BOTH, expand=True)
        
        # Insert the complexity information
        complexity_info = """Best Case: O(n log n)
Average Case: O(n log n)
Worst Case: O(n log n)

Description:
MergeSort is a stable, divide-and-conquer algorithm that divides the array into halves, sorts them, and then merges them. It always divides the array in half, leading to consistent O(n log n) performance, but requires O(n) additional space."""
        
        complexity_text.insert(tk.END, complexity_info)
        complexity_text.config(state=tk.DISABLED)
        
        # OK button
        button_frame = ttk.Frame(content_frame)
        button_frame.pack(pady=(10, 0))
        
        ok_button = ttk.Button(
            button_frame,
            text="OK",
            command=complexity_window.destroy
        )
        ok_button.pack()
    
    def reset_sort(self):
        self.merge_steps = []
        self.current_step = 0
        self.sorting = False
        self.step_btn.config(state=tk.DISABLED)
        self.step_text.config(state=tk.NORMAL)
        self.step_text.delete(1.0, tk.END)
        self.step_text.insert(tk.END, "Enter array values or choose array type, then click 'Generate Array'.")
        self.step_text.config(state=tk.DISABLED)
    
    def reset(self):
        self.reset_sort()
        if self.array:
            self.visualize_array()
    
    def compare_performance(self):
        # Create a new window for performance comparison
        performance_window = tk.Toplevel(self.root)
        performance_window.title("Performance Comparison")
        performance_window.geometry("600x400")

        # Generate data for performance comparison
        import numpy as np
        import time
        sizes = [10, 50, 100, 200, 500, 1000]
        random_times = []
        sorted_times = []
        reversed_times = []

        for size in sizes:
            random_array = random.sample(range(1, size * 10), size)
            sorted_array = list(range(1, size + 1))
            reversed_array = list(range(size, 0, -1))

            # Measure time for random array
            start = time.time()
            self.generate_merge_steps(random_array.copy())
            random_times.append(time.time() - start)

            # Measure time for sorted array
            start = time.time()
            self.generate_merge_steps(sorted_array.copy())
            sorted_times.append(time.time() - start)

            # Measure time for reversed array
            start = time.time()
            self.generate_merge_steps(reversed_array.copy())
            reversed_times.append(time.time() - start)

        # Plot the results
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(sizes, random_times, label="Random", marker='o')
        ax.plot(sizes, sorted_times, label="Sorted", marker='o')
        ax.plot(sizes, reversed_times, label="Reversed", marker='o')

        ax.set_title("Merge Sort Performance Comparison")
        ax.set_xlabel("Array Size")
        ax.set_ylabel("Time (seconds)")
        ax.legend()

        # Embed the plot in the Tkinter window
        canvas = FigureCanvasTkAgg(fig, master=performance_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Add a close button
        close_btn = ttk.Button(performance_window, text="Close", command=performance_window.destroy)
        close_btn.pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = MergeSortVisualization(root)
    root.mainloop()