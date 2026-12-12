"""Tk calculator with a deliberately small, safe arithmetic AST evaluator."""
import ast
import operator
import tkinter as tk
from tkinter import ttk

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow, ast.UAdd: operator.pos, ast.USub: operator.neg}

def safe_calculate(expression):
    if len(expression) > 160: raise ValueError("Expression is too long")
    try: tree = ast.parse(expression, mode="eval")
    except SyntaxError as exc: raise ValueError("Invalid expression") from exc
    def visit(node, depth=0):
        if depth > 20: raise ValueError("Expression is too complex")
        if isinstance(node, ast.Expression): return visit(node.body, depth + 1)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            if abs(node.value) > 1e100: raise ValueError("Number is too large")
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            left, right = visit(node.left, depth + 1), visit(node.right, depth + 1)
            if isinstance(node.op, ast.Pow) and abs(right) > 100: raise ValueError("Exponent is too large")
            result = OPS[type(node.op)](left, right)
            if isinstance(result, complex) or abs(result) > 1e100: raise ValueError("Result is out of range")
            return result
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS: return OPS[type(node.op)](visit(node.operand, depth + 1))
        raise ValueError("Only basic arithmetic is allowed")
    try: return visit(tree)
    except (ZeroDivisionError, OverflowError) as exc: raise ValueError(str(exc)) from exc

class Calculator:
    def __init__(self, root):
        self.root, self.expression, self.history = root, tk.StringVar(), []
        root.title("SAMYAR Calculator"); root.geometry("360x500"); root.minsize(320, 420); root.configure(bg="#101827")
        style = ttk.Style(); style.theme_use("clam"); style.configure("TButton", font=("Segoe UI", 13), padding=10)
        entry = tk.Entry(root, textvariable=self.expression, font=("Segoe UI", 24), justify="right", bg="#1d2b42", fg="white", insertbackground="white", relief="flat")
        entry.pack(fill="x", padx=16, pady=18, ipady=14); entry.focus_set()
        entry.bind("<Return>", lambda _e: self.calculate()); entry.bind("<Escape>", lambda _e: self.clear())
        grid = tk.Frame(root, bg="#101827"); grid.pack(fill="both", expand=True, padx=12)
        keys = ["7","8","9","/","4","5","6","*","1","2","3","-","0",".","(",")","C","⌫","%","+","="]
        for i, key in enumerate(keys): ttk.Button(grid, text=key, command=lambda k=key: self.press(k)).grid(row=i//4, column=i%4, sticky="nsew", padx=3, pady=3)
        for c in range(4): grid.columnconfigure(c, weight=1)
        for r in range(6): grid.rowconfigure(r, weight=1)
        self.history_label = tk.Label(root, text="History: empty", bg="#101827", fg="#9eb0ca", anchor="w"); self.history_label.pack(fill="x", padx=16, pady=12)
    def press(self, key):
        if key == "C": self.clear()
        elif key == "⌫": self.expression.set(self.expression.get()[:-1])
        elif key == "=": self.calculate()
        else: self.expression.set(self.expression.get() + key)
    def clear(self): self.expression.set("")
    def calculate(self):
        try:
            source = self.expression.get(); result = safe_calculate(source); shown = str(result); self.history.append(f"{source} = {shown}")
            self.history_label.config(text="History: " + " | ".join(self.history[-3:])); self.expression.set(shown)
        except ValueError as exc: self.expression.set("Error: " + str(exc))

if __name__ == "__main__":
    root = tk.Tk(); Calculator(root); root.mainloop()
