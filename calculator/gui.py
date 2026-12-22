import tkinter as tk

from .engine import CalculatorError, evaluate, format_result

BG, PANEL, TEXT, MUTED = "#0f172a", "#1e293b", "#f8fafc", "#94a3b8"
ACCENT, OPERATOR = "#22c55e", "#334155"
BUTTONS = [
    ["C", "(", ")", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["0", ",", "^", "="],
    ["√", "%", "ans", "⌫"],
]


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Kalkulator")
        self.configure(bg=BG, padx=14, pady=14)
        self.minsize(330, 520)
        self.ans = 0
        self.history = tk.Label(self, bg=BG, fg=MUTED, anchor="e", justify="right", height=3, font=("Segoe UI", 11))
        self.history.grid(row=0, column=0, columnspan=4, sticky="ew")
        self.lines: list[str] = []
        self.entry = tk.Entry(
            self, bg=PANEL, fg=TEXT, insertbackground=TEXT, relief="flat", justify="right", font=("Segoe UI", 24)
        )
        self.entry.grid(row=1, column=0, columnspan=4, sticky="ew", ipady=12, pady=(6, 12))
        self.entry.focus_set()
        self.entry.bind("<Return>", lambda _e: self.calculate())
        self.entry.bind("<Escape>", lambda _e: self.press("C"))
        for r, row in enumerate(BUTTONS, start=2):
            self.rowconfigure(r, weight=1)
            for c, label in enumerate(row):
                self.columnconfigure(c, weight=1, uniform="b")
                color = ACCENT if label == "=" else PANEL if label.isdigit() or label == "," else OPERATOR
                tk.Button(
                    self,
                    text=label,
                    bg=color,
                    fg=TEXT,
                    activebackground=MUTED,
                    relief="flat",
                    bd=0,
                    font=("Segoe UI", 15),
                    command=lambda x=label: self.press(x),
                ).grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

    def press(self, label: str) -> None:
        if label == "=":
            self.calculate()
        elif label == "C":
            self.entry.delete(0, tk.END)
        elif label == "⌫":
            position = self.entry.index(tk.INSERT)
            if position:
                self.entry.delete(position - 1)
        else:
            self.entry.insert(tk.INSERT, "√(" if label == "√" else label)

    def calculate(self) -> None:
        text = self.entry.get()
        try:
            self.ans = evaluate(text, self.ans)
        except CalculatorError as error:
            self.history.config(text=f"Błąd: {error}", fg="#f87171")
            return
        result = format_result(self.ans)
        self.lines = [*self.lines, f"{text} = {result}"][-3:]
        self.history.config(text="\n".join(self.lines), fg=MUTED)
        self.entry.delete(0, tk.END)
        self.entry.insert(0, result.replace(".", ","))


def run() -> None:
    Calculator().mainloop()
