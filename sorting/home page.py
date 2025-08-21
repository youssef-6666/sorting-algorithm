import tkinter as tk
from tkinter import ttk, messagebox
import importlib.util
import sys
import os

class SortingAlgorithmsHome:
    def __init__(self, root):
        self.root = root
        self.root.title("Let's Learn Sorting Algorithms")
        self.root.geometry("800x500")
        
        # Enhanced GUI with modern design and interactivity
        # Configure styles
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f0f8ff')  # Light blue background
        self.style.configure('TLabel', background='#f0f8ff', font=('Arial', 14))
        self.style.configure('Title.TLabel', font=('Arial', 28, 'bold'), background='#f0f8ff')
        self.style.configure('TButton', font=('Arial', 16, 'bold'), padding=10)
        self.style.map('TButton', background=[('active', '#add8e6')])  # Hover effect for buttons
        self.style.configure('Info.TLabelframe.Label', font=('Arial', 18, 'bold'))  # Larger font for LabelFrame title

        # Create main container
        self.main_frame = ttk.Frame(root, style='TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        self.title_label = ttk.Label(
            self.main_frame, 
            text="Let's Learn Sorting Algorithms",
            style='Title.TLabel'
        )
        self.title_label.pack(pady=(20, 40))
        
        # Description
        desc_text = (
            "This interactive application helps you visualize and understand\n"
            "different sorting algorithms step by step.\n"
            "Select an algorithm to begin learning:"
        )
        self.desc_label = ttk.Label(
            self.main_frame, 
            text=desc_text,
            justify=tk.CENTER,
            style='TLabel'
        )
        self.desc_label.pack(pady=(0, 40))
        
        # Buttons frame
        self.buttons_frame = ttk.Frame(self.main_frame, style='TFrame')
        self.buttons_frame.pack()
        
        # Button 1 - Insertion Sort
        self.insertion_btn = ttk.Button(
            self.buttons_frame,
            text="Insertion Sort",
            command=self.open_insertion_sort,
            width=20
        )
        self.insertion_btn.grid(row=0, column=0, padx=15, pady=10)
        
        # Button 2 - Merge Sort
        self.merge_btn = ttk.Button(
            self.buttons_frame,
            text="Merge Sort",
            command=self.open_merge_sort,
            width=20
        )
        self.merge_btn.grid(row=0, column=1, padx=15, pady=10)
        
        # Button 3 - Quick Sort
        self.quick_btn = ttk.Button(
            self.buttons_frame,
            text="Quick Sort",
            command=self.open_quick_sort,
            width=20
        )
        self.quick_btn.grid(row=0, column=2, padx=15, pady=10)
        
        # Replace the Listbox with a Menubutton styled as a dropdown list for video links
        self.educational_video_btn = ttk.Menubutton(
            self.main_frame,
            text="Educational Videos",
            direction="below",
            width=20
        )

        # Create a menu for the Menubutton
        self.video_menu = tk.Menu(self.educational_video_btn, tearoff=0)
        self.video_menu.add_command(
            label="Insertion Sort",
            command=lambda: self.open_video("https://youtu.be/O0VbBkUvriI?si=Ffg9O1Hdtjl7bqBf")
        )
        self.video_menu.add_command(
            label="Merge Sort",
            command=lambda: self.open_video("https://youtu.be/Ns7tGNbtvV4?si=x9_qBSK1D-bF8ZNH")
        )
        self.video_menu.add_command(
            label="Quick Sort",
            command=lambda: self.open_video("https://youtu.be/kUon6854joI?si=870xQ_HiowbYSA7Y")
        )

        self.educational_video_btn.configure(menu=self.video_menu)
        self.educational_video_btn.pack(pady=(10, 20))
        
        # Algorithm info frame
        self.info_frame = ttk.LabelFrame(
            self.main_frame,
            text="Algorithm Information",
            padding=(20, 10),
            style='Info.TLabelframe'
        )
        self.info_frame.pack(fill=tk.BOTH, expand=True, pady=(30, 10))
        
        # Add a scrollable text area for the info frame
        self.info_canvas = tk.Canvas(self.info_frame, bg="#f0f8ff", highlightthickness=0)
        self.info_scrollbar = ttk.Scrollbar(self.info_frame, orient=tk.VERTICAL, command=self.info_canvas.yview)
        self.info_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.info_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.info_canvas.configure(yscrollcommand=self.info_scrollbar.set)

        self.info_content = ttk.Frame(self.info_canvas, style='TFrame')
        self.info_canvas.create_window((0, 0), window=self.info_content, anchor="nw")

        # Info text
        self.info_label = ttk.Label(
            self.info_content,
            text="",
            justify=tk.LEFT,
            style='TLabel'
        )
        self.info_label.pack(anchor=tk.W, padx=10, pady=10)

        # Add all algorithm information to the home page
        all_info_text = (
            "Quick Sort:\n"
            "- Divide-and-conquer algorithm\n"
            "- In-place sorting (uses small additional memory)\n"
            "- Average case: O(n log n)\n"
            "- Worst case: O(n²) but can be avoided with good pivot selection\n"
            "- Not stable (equal elements may not maintain original order)\n\n"
            "Merge Sort:\n"
            "- Divide-and-conquer algorithm\n"
            "- Requires O(n) additional space\n"
            "- Always O(n log n) time complexity\n"
            "- Stable sort (maintains relative order of equal elements)\n"
            "- Good for linked lists and large datasets\n\n"
            "Insertion Sort:\n"
            "- Simple implementation\n"
            "- Efficient for small datasets\n"
            "- Best case (already sorted): O(n)\n"
            "- Worst case (reverse sorted): O(n²)\n"
            "- Stable sort\n"
            "- In-place (requires only O(1) additional space)"
        )

        self.info_label.config(text=all_info_text)

        # Update the scroll region
        self.info_content.update_idletasks()
        self.info_canvas.config(scrollregion=self.info_canvas.bbox("all"))
    
    def update_info_text(self, algorithm):
        info_texts = {
            "quick": (
                "Quick Sort:\n"
                "- Divide-and-conquer algorithm\n"
                "- In-place sorting (uses small additional memory)\n"
                "- Average case: O(n log n)\n"
                "- Worst case: O(n²) but can be avoided with good pivot selection\n"
                "- Not stable (equal elements may not maintain original order)"
            ),
            "merge": (
                "Merge Sort:\n"
                "- Divide-and-conquer algorithm\n"
                "- Requires O(n) additional space\n"
                "- Always O(n log n) time complexity\n"
                "- Stable sort (maintains relative order of equal elements)\n"
                "- Good for linked lists and large datasets"
            ),
            "insertion": (
                "Insertion Sort:\n"
                "- Simple implementation\n"
                "- Efficient for small datasets\n"
                "- Best case (already sorted): O(n)\n"
                "- Worst case (reverse sorted): O(n²)\n"
                "- Stable sort\n"
                "- In-place (requires only O(1) additional space)"
            )
        }
        self.info_frame.pack(fill=tk.BOTH, expand=True, pady=(30, 10))
        self.info_label.config(text=info_texts[algorithm])
    
    def update_explanation(self, text):
        if self.explanation_label.winfo_exists():  # Check if the widget exists
            self.explanation_label.config(text=text)
    
    def run_algorithm(self, filename, class_name):
        """Dynamically import and run the specified algorithm class"""
        try:
            # Hide the home window
            self.root.withdraw()
            
            # Dynamically import the module
            spec = importlib.util.spec_from_file_location(filename[:-3], filename)
            module = importlib.util.module_from_spec(spec)
            sys.modules[filename[:-3]] = module
            spec.loader.exec_module(module)
            
            # Get the class and create instance
            algorithm_class = getattr(module, class_name)
            new_root = tk.Toplevel(self.root)
            algorithm_class(new_root)
            
            # Handle window close
            new_root.protocol("WM_DELETE_WINDOW", lambda: self.on_algorithm_close(new_root))
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to run {filename}:\n{str(e)}")
            self.root.deiconify()
    
    def on_algorithm_close(self, window):
        """Handle when an algorithm window is closed"""
        # Stop any ongoing processes in the algorithm window
        if hasattr(window, "stop_sorting"):
            window.stop_sorting()  # Call a method to stop sorting if it exists

        # Destroy the window and re-show the main window
        window.destroy()
        self.root.deiconify()
    
    def open_insertion_sort(self):
        self.update_info_text("insertion")
        self.run_algorithm("insertion.py", "InsertionSortVisualizer")
    
    def open_merge_sort(self):
        self.update_info_text("merge")
        self.run_algorithm("input merge.py", "MergeSortVisualization")
    
    def open_quick_sort(self):
        self.update_info_text("quick")
        self.run_algorithm("quick.py", "QuickSortVisualizer")
    
    def open_video(self, url):
        import webbrowser
        webbrowser.open(url)

if __name__ == "__main__":
    root = tk.Tk()
    app = SortingAlgorithmsHome(root)
    root.mainloop()