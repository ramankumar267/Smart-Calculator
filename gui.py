import tkinter as tk
from logic import evaluate_expression, solve_for_x
# NEW: Import history functions
from history import save_to_history, show_history_window

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Scientific Calculator")
        self.root.geometry("400x700") # Increased height for new buttons
        self.root.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_display()
        self.create_buttons()
        self.create_smart_panel()

    def create_display(self):
        input_frame = tk.Frame(self.root, width=312, height=50, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
        input_frame.pack(side=tk.TOP)
        
        input_field = tk.Entry(input_frame, font=('arial', 24, 'bold'), textvariable=self.input_text, width=50, bg="#eee", bd=0, justify=tk.RIGHT)
        input_field.grid(row=0, column=0)
        input_field.pack(ipady=15)

    def create_buttons(self):
        btns_frame = tk.Frame(self.root, width=312, height=322.5, bg="grey")
        btns_frame.pack()

        buttons = [
            ('sin', 1, 0), ('cos', 1, 1), ('tan', 1, 2), ('log', 1, 3),
            ('(', 2, 0), (')', 2, 1), ('sqrt', 2, 2), ('^', 2, 3),
            ('C', 3, 0), ('/', 3, 1), ('*', 3, 2), ('DEL', 3, 3),
            ('7', 4, 0), ('8', 4, 1), ('9', 4, 2), ('-', 4, 3),
            ('4', 5, 0), ('5', 5, 1), ('6', 5, 2), ('+', 5, 3),
            ('1', 6, 0), ('2', 6, 1), ('3', 6, 2), ('=', 6, 3),
            ('0', 7, 0), ('.', 7, 1), ('x', 7, 2), ('pi', 7, 3)
        ]

        for (text, row, col) in buttons:
            if text == '=':
                self.create_btn(btns_frame, text, row, col, self.on_equal, bg="#eee")
            elif text == 'C':
                self.create_btn(btns_frame, text, row, col, self.on_clear, bg="#f88")
            elif text == 'DEL':
                self.create_btn(btns_frame, text, row, col, self.on_delete, bg="#fb8")
            else:
                self.create_btn(btns_frame, text, row, col, lambda t=text: self.on_click(t))

    def create_btn(self, frame, text, row, col, command, bg="#fff"):
        tk.Button(frame, text=text, fg="black", width=10, height=3, bd=0, bg=bg, cursor="hand2", command=command).grid(row=row, column=col, padx=1, pady=1)

    def create_smart_panel(self):
        frame = tk.Frame(self.root, bg="#ddd")
        frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True)
        
        # Row for Smart Buttons
        btn_container = tk.Frame(frame, bg="#ddd")
        btn_container.pack(fill=tk.X, pady=5)

        # Solve Button
        solve_btn = tk.Button(btn_container, text="SOLVE FOR X", fg="white", bg="blue", font=('arial', 10, 'bold'), height=2, cursor="hand2", command=self.on_solve)
        solve_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)

        # NEW: History Button
        hist_btn = tk.Button(btn_container, text="HISTORY", fg="white", bg="green", font=('arial', 10, 'bold'), height=2, cursor="hand2", command=self.on_history)
        hist_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
        
        tk.Label(frame, text="Use 'x' for algebra (e.g. 2*x - 10)", bg="#ddd").pack(pady=2)

    # --- Interaction Handlers ---

    def on_click(self, item):
        self.expression += str(item)
        self.input_text.set(self.expression)

    def on_clear(self):
        self.expression = ""
        self.input_text.set("")

    def on_delete(self):
        self.expression = self.expression[:-1]
        self.input_text.set(self.expression)

    def on_equal(self):
        original_expr = self.expression # Keep copy for history
        result = evaluate_expression(self.expression)
        
        self.input_text.set(result)
        self.expression = result
        
        # Save to history if valid
        if result != "Error":
            save_to_history(original_expr, result)

    def on_solve(self):
        original_expr = self.expression
        result = solve_for_x(self.expression)
        
        self.input_text.set(result)
        self.expression = "" 
        
        # Save to history if valid
        if "Error" not in result:
             save_to_history(f"Solve({original_expr})", result)

    def on_history(self):
        show_history_window(self.root)