import tkinter as tk
import math
import ast
import random
from fractions import Fraction
from datetime import datetime


# ==========================================
# NEXUS CALCULATOR
# Version 2.0
# ==========================================

BG = "#080D18"
PANEL = "#111A2B"
CARD = "#19263C"
CYAN = "#00E5FF"
BLUE = "#286DFF"
PURPLE = "#A66CFF"
WHITE = "#F0F6FF"
GRAY = "#8293AC"
GREEN = "#00E6A0"
RED = "#FF5577"


class NexusCalculator:

    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS // Calculator")
        self.root.geometry("1050x720")
        self.root.minsize(850, 620)
        self.root.configure(bg=BG)

        self.expression = ""
        self.mode = "DECIMAL"
        self.history = []

        self.create_background()
        self.create_interface()
        self.update_clock()
        self.animate_background()
        self.root.bind("<Key>", self.keyboard_input)

    # ======================================
    # BACKGROUND
    # ======================================

    def create_background(self):
        self.background = tk.Canvas(
            self.root,
            bg=BG,
            highlightthickness=0
        )
        self.background.place(
            x=0, y=0,
            relwidth=1,
            relheight=1
        )

        # Place the animation canvas behind the interface.
        self.root.tk.call("lower", self.background._w)

        self.particles = []
        for _ in range(55):
            self.particles.append({
                "x": random.randint(0, 1050),
                "y": random.randint(0, 720),
                "speed": random.uniform(0.3, 1.2),
                "size": random.randint(1, 3)
            })

    def animate_background(self):
        self.background.delete("particle")
        width = max(self.root.winfo_width(), 1)
        height = max(self.root.winfo_height(), 1)

        for particle in self.particles:
            particle["y"] -= particle["speed"]

            if particle["y"] < 0:
                particle["y"] = height
                particle["x"] = random.randint(0, width)

            x = particle["x"]
            y = particle["y"]
            size = particle["size"]

            self.background.create_oval(
                x, y, x + size, y + size,
                fill=CYAN,
                outline="",
                tags="particle"
            )

        self.root.after(40, self.animate_background)

    # ======================================
    # MAIN INTERFACE
    # ======================================

    def create_interface(self):
        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True, padx=25, pady=18)

        header = tk.Frame(main, bg=BG)
        header.pack(fill="x", pady=(0, 18))

        tk.Label(
            header,
            text="NEXUS",
            font=("Segoe UI", 27, "bold"),
            fg=CYAN,
            bg=BG
        ).pack(side="left")

        tk.Label(
            header,
            text="ADVANCED MATHEMATICAL SYSTEM",
            font=("Consolas", 9),
            fg=GRAY,
            bg=BG
        ).pack(side="left", padx=15, pady=15)

        self.clock = tk.Label(
            header,
            text="",
            font=("Consolas", 11),
            fg=CYAN,
            bg=BG
        )
        self.clock.pack(side="right")

        content = tk.Frame(main, bg=BG)
        content.pack(fill="both", expand=True)

        left = tk.Frame(
            content,
            bg=PANEL,
            highlightbackground="#263750",
            highlightthickness=1
        )
        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        display = tk.Frame(left, bg="#0B1424")
        display.pack(fill="x", padx=15, pady=15)

        tk.Label(
            display,
            text="CALCULATION TERMINAL",
            font=("Consolas", 9),
            fg=CYAN,
            bg="#0B1424"
        ).pack(anchor="w", padx=15, pady=(12, 5))

        self.expression_label = tk.Label(
            display,
            text="",
            font=("Consolas", 16),
            fg=GRAY,
            bg="#0B1424",
            anchor="e"
        )
        self.expression_label.pack(fill="x", padx=15, pady=10)

        self.result_label = tk.Label(
            display,
            text="0",
            font=("Segoe UI", 34, "bold"),
            fg=WHITE,
            bg="#0B1424",
            anchor="e"
        )
        self.result_label.pack(fill="x", padx=15, pady=(5, 15))

        mode_frame = tk.Frame(left, bg=PANEL)
        mode_frame.pack(fill="x", padx=15)

        self.mode_label = tk.Label(
            mode_frame,
            text="MODE : DECIMAL",
            font=("Consolas", 10),
            fg=GREEN,
            bg=PANEL
        )
        self.mode_label.pack(side="left")

        self.make_button(
            mode_frame,
            "CHANGE MODE",
            self.change_mode,
            PURPLE
        ).pack(side="right")

        button_frame = tk.Frame(left, bg=PANEL)
        button_frame.pack(fill="both", expand=True, padx=12, pady=12)

        buttons = [
            ["AC", "DEL", "(", ")", "÷"],
            ["sin", "cos", "tan", "√", "×"],
            ["7", "8", "9", "%", "-"],
            ["4", "5", "6", "x²", "+"],
            ["1", "2", "3", "1/x", "="],
            ["0", ".", "log", "π", "e"]
        ]

        for row in range(6):
            button_frame.rowconfigure(row, weight=1)

        for col in range(5):
            button_frame.columnconfigure(col, weight=1)

        for row_index, row in enumerate(buttons):
            for col_index, value in enumerate(row):
                color = CARD

                if value in ["+", "-", "×", "÷", "="]:
                    color = BLUE
                elif value in ["AC", "DEL"]:
                    color = "#48263B"
                elif value in [
                    "sin", "cos", "tan", "√", "x²",
                    "1/x", "log", "%", "π", "e"
                ]:
                    color = "#26334D"

                button = self.make_button(
                    button_frame,
                    value,
                    lambda v=value: self.press(v),
                    color
                )
                button.grid(
                    row=row_index,
                    column=col_index,
                    sticky="nsew",
                    padx=3,
                    pady=3
                )

        right = tk.Frame(
            content,
            bg=PANEL,
            width=245,
            highlightbackground="#263750",
            highlightthickness=1
        )
        right.pack(side="right", fill="y")
        right.pack_propagate(False)

        tk.Label(
            right,
            text="SYSTEM STATUS",
            font=("Consolas", 12, "bold"),
            fg=CYAN,
            bg=PANEL
        ).pack(anchor="w", padx=15, pady=20)

        self.status = tk.Label(
            right,
            text="● SYSTEM ONLINE",
            font=("Consolas", 9),
            fg=GREEN,
            bg=PANEL
        )
        self.status.pack(anchor="w", padx=15)

        tk.Label(
            right,
            text="CALCULATION HISTORY",
            font=("Consolas", 10),
            fg=WHITE,
            bg=PANEL
        ).pack(anchor="w", padx=15, pady=(35, 12))

        self.history_box = tk.Listbox(
            right,
            bg="#0B1424",
            fg=WHITE,
            font=("Consolas", 9),
            bd=0,
            highlightthickness=0,
            selectbackground=BLUE,
            activestyle="none"
        )
        self.history_box.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=5
        )
        self.history_box.bind(
            "<<ListboxSelect>>",
            self.select_history
        )

        self.make_button(
            right,
            "CLEAR HISTORY",
            self.clear_history,
            "#48263B"
        ).pack(fill="x", padx=12, pady=12)

        tk.Label(
            main,
            text="NEXUS ENGINE // PYTHON 3.12",
            font=("Consolas", 8),
            fg=GRAY,
            bg=BG
        ).pack(pady=(12, 0))

    # ======================================
    # BUTTON DESIGN
    # ======================================

    def make_button(self, parent, text, command, color):
        button = tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg=WHITE,
            activebackground=CYAN,
            activeforeground=BG,
            font=("Segoe UI", 10, "bold"),
            bd=0,
            cursor="hand2",
            relief="flat"
        )

        button.bind(
            "<Enter>",
            lambda event: button.config(fg=CYAN)
        )
        button.bind(
            "<Leave>",
            lambda event: button.config(fg=WHITE)
        )
        return button

    # ======================================
    # BUTTON LOGIC
    # ======================================

    def press(self, value):
        if value == "AC":
            self.expression = ""

        elif value == "DEL":
            self.expression = self.expression[:-1]

        elif value == "=":
            self.calculate()
            return

        elif value == "%":
            if self.expression and (
                self.expression[-1].isdigit()
                or self.expression[-1] == ")"
            ):
                self.expression += "/100"

        elif value == "√":
            self.expression += "sqrt("

        elif value == "x²":
            self.expression += "**2"

        elif value == "1/x":
            self.expression = "1/(" + self.expression + ")"

        elif value in ["sin", "cos", "tan", "log"]:
            self.expression += value + "("

        elif value == "π":
            self.expression += "pi"

        elif value == "e":
            self.expression += "e"

        else:
            symbols = {"×": "*", "÷": "/"}
            self.expression += symbols.get(value, value)

        self.status.config(
            text="● INPUT RECEIVED",
            fg=CYAN
        )
        self.update_display()

    # ======================================
    # SAFE MATHEMATICAL ENGINE
    # ======================================

    def evaluate(self, expression):
        functions = {
            "sqrt": math.sqrt,
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "log": math.log10,
            "ln": math.log,
            "abs": abs
        }

        constants = {
            "pi": math.pi,
            "e": math.e
        }

        tree = ast.parse(expression, mode="eval")

        def solve(node):
            if isinstance(node, ast.Expression):
                return solve(node.body)

            if isinstance(node, ast.Constant):
                if type(node.value) not in (int, float):
                    raise ValueError("Invalid number")
                return node.value

            if isinstance(node, ast.BinOp):
                a = solve(node.left)
                b = solve(node.right)

                if isinstance(node.op, ast.Add):
                    result = a + b
                elif isinstance(node.op, ast.Sub):
                    result = a - b
                elif isinstance(node.op, ast.Mult):
                    result = a * b
                elif isinstance(node.op, ast.Div):
                    result = a / b
                elif isinstance(node.op, ast.Pow):
                    if abs(b) > 100:
                        raise ValueError("Exponent too large")
                    result = a ** b
                else:
                    raise ValueError("Invalid operator")

                if isinstance(result, complex):
                    raise ValueError("Complex result")

                if isinstance(result, (int, float)):
                    if not math.isfinite(result):
                        raise ValueError("Invalid result")

                return result

            if isinstance(node, ast.UnaryOp):
                value = solve(node.operand)

                if isinstance(node.op, ast.USub):
                    return -value
                if isinstance(node.op, ast.UAdd):
                    return value

                raise ValueError("Invalid unary operator")

            if isinstance(node, ast.Name):
                if node.id in constants:
                    return constants[node.id]
                raise ValueError("Unknown constant")

            if isinstance(node, ast.Call):
                if not isinstance(node.func, ast.Name):
                    raise ValueError("Invalid function")

                name = node.func.id

                if name not in functions:
                    raise ValueError("Unknown function")

                if len(node.args) != 1:
                    raise ValueError("One argument required")

                return functions[name](solve(node.args[0]))

            raise ValueError("Invalid expression")

        return solve(tree)

    # ======================================
    # CALCULATE
    # ======================================

    def calculate(self):
        if not self.expression:
            return

        original = self.expression

        try:
            result = self.evaluate(original)

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError("Invalid result")

            self.add_history(original, result)
            self.expression = self.format_number(result)

            self.status.config(
                text="● CALCULATION SUCCESS",
                fg=GREEN
            )

        except Exception:
            self.status.config(
                text="● INVALID EXPRESSION",
                fg=RED
            )
            self.result_label.config(text="ERROR")
            return

        self.update_display()

    # ======================================
    # NUMBER FORMATTING
    # ======================================

    def format_number(self, value):
        if isinstance(value, float):
            if value.is_integer():
                return str(int(value))
            return f"{value:.12g}"

        return str(value)

    # ======================================
    # DISPLAY
    # ======================================

    def update_display(self):
        self.expression_label.config(text=self.expression)

        if not self.expression:
            output = "0"
        else:
            try:
                result = self.evaluate(self.expression)

                if self.mode == "FRACTION":
                    output = str(
                        Fraction(result).limit_denominator(100000)
                    )
                else:
                    output = self.format_number(result)

            except Exception:
                output = "..."

        self.result_label.config(text=output)

    # ======================================
    # MODE
    # ======================================

    def change_mode(self):
        self.mode = (
            "FRACTION" if self.mode == "DECIMAL"
            else "DECIMAL"
        )

        self.mode_label.config(
            text=f"MODE : {self.mode}"
        )
        self.update_display()

    # ======================================
    # HISTORY
    # ======================================

    def add_history(self, expression, result):
        result_text = self.format_number(result)
        item = f"{expression} = {result_text}"

        self.history.append({
            "expression": expression,
            "result": result_text
        })

        self.history_box.insert(tk.END, item)

    def select_history(self, event):
        selected = self.history_box.curselection()

        if not selected:
            return

        item = self.history[selected[0]]
        self.expression = item["expression"]
        self.update_display()

    def clear_history(self):
        self.history.clear()
        self.history_box.delete(0, tk.END)

    # ======================================
    # KEYBOARD
    # ======================================

    def keyboard_input(self, event):
        key = event.char

        if key in "0123456789.+-*/()":
            self.expression += key
            self.update_display()

        elif event.keysym == "Return":
            self.calculate()

        elif event.keysym == "BackSpace":
            self.expression = self.expression[:-1]
            self.update_display()

        elif event.keysym == "Escape":
            self.expression = ""
            self.update_display()

    # ======================================
    # CLOCK
    # ======================================

    def update_clock(self):
        current = datetime.now().strftime("%H:%M:%S")
        self.clock.config(text=current)
        self.root.after(1000, self.update_clock)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    root = tk.Tk()
    app = NexusCalculator(root)
    root.mainloop()
