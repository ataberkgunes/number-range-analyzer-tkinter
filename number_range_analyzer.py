"""Tkinter interface for the number range analyzer."""

import tkinter as tk
from tkinter import messagebox, ttk

from number_analysis import (
    find_divisible_numbers,
    find_primes,
    list_numbers,
)


class NumberRangeAnalyzer:
    def __init__(self, root):
        self.root = root
        root.title("Number Range Analyzer")
        root.geometry("820x560")
        root.minsize(680, 470)

        self.start = tk.StringVar()
        self.end = tk.StringVar()
        self.count = tk.StringVar(value="0")
        self.total = tk.StringVar(value="0")
        self.operation = tk.StringVar(value="No operation selected")

        content = ttk.Frame(root, padding=20)
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=1)
        content.rowconfigure(4, weight=1)

        ttk.Label(content, text="Number Range Analyzer",
                  font=("Arial", 20, "bold")).grid(row=0, column=0, sticky="w")
        ttk.Label(content, text="Enter an inclusive range and choose an operation.").grid(
            row=1, column=0, sticky="w", pady=(4, 16))

        inputs = ttk.Frame(content)
        inputs.grid(row=2, column=0, sticky="ew")
        for column, (label, variable) in enumerate(
                (("Start", self.start), ("End", self.end))):
            ttk.Label(inputs, text=label).grid(row=0, column=column * 2, padx=(0, 8))
            field = ttk.Entry(inputs, textvariable=variable, width=16)
            field.grid(row=0, column=column * 2 + 1, padx=(0, 20), sticky="ew")
            inputs.columnconfigure(column * 2 + 1, weight=1)
            if column == 0:
                self.start_entry = field

        buttons = ttk.Frame(content)
        buttons.grid(row=3, column=0, sticky="ew", pady=16)
        for index, divisor in enumerate((2, 3, 4, 5, 9)):
            ttk.Button(
                buttons, text=f"Divisible by {divisor}",
                command=lambda d=divisor: self.run(
                    f"Divisible by {d}", lambda start, end: find_divisible_numbers(start, end, d)),
            ).grid(row=0, column=index, padx=2, pady=2, sticky="ew")
            buttons.columnconfigure(index, weight=1)

        ttk.Button(buttons, text="Prime numbers",
                   command=lambda: self.run("Prime numbers", find_primes)).grid(
                       row=1, column=0, columnspan=2, padx=2, pady=2, sticky="ew")
        ttk.Button(buttons, text="List all numbers",
                   command=lambda: self.run("All numbers", list_numbers)).grid(
                       row=1, column=2, columnspan=2, padx=2, pady=2, sticky="ew")
        ttk.Button(buttons, text="Reset", command=self.reset).grid(
            row=1, column=4, padx=2, pady=2, sticky="ew")

        results_frame = ttk.Frame(content)
        results_frame.grid(row=4, column=0, sticky="nsew")
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        self.results = tk.Text(results_frame, wrap="none", font=("Consolas", 11),
                               state="disabled", height=10)
        scroll = ttk.Scrollbar(results_frame, orient="vertical", command=self.results.yview)
        self.results.configure(yscrollcommand=scroll.set)
        self.results.grid(row=0, column=0, sticky="nsew")
        scroll.grid(row=0, column=1, sticky="ns")

        summary = ttk.Frame(content)
        summary.grid(row=5, column=0, sticky="ew", pady=(12, 0))
        for column, (label, variable) in enumerate(
                (("Count", self.count), ("Sum", self.total), ("Operation", self.operation))):
            summary.columnconfigure(column, weight=1)
            ttk.Label(summary, text=label).grid(row=0, column=column, sticky="w", padx=6)
            ttk.Label(summary, textvariable=variable, font=("Arial", 12, "bold")).grid(
                row=1, column=column, sticky="w", padx=6)

        root.bind("<Return>", lambda event: self.run("All numbers", list_numbers))
        root.bind("<Escape>", lambda event: self.reset())
        self.start_entry.focus_set()

    def show_results(self, numbers):
        self.results.configure(state="normal")
        self.results.delete("1.0", "end")
        self.results.insert("1.0", "\n".join(map(str, numbers)) or "No matching numbers.")
        self.results.configure(state="disabled")

    def run(self, label, operation):
        try:
            start, end = int(self.start.get()), int(self.end.get())
        except ValueError:
            messagebox.showerror("Invalid input", "Enter whole numbers for both range limits.",
                                 parent=self.root)
            return
        try:
            numbers = operation(start, end)
        except ValueError as error:
            messagebox.showerror("Invalid range", str(error), parent=self.root)
            return

        self.show_results(numbers)
        self.count.set(str(len(numbers)))
        self.total.set(str(sum(numbers)))
        self.operation.set(label)

    def reset(self):
        self.start.set("")
        self.end.set("")
        self.count.set("0")
        self.total.set("0")
        self.operation.set("No operation selected")
        self.results.configure(state="normal")
        self.results.delete("1.0", "end")
        self.results.configure(state="disabled")
        self.start_entry.focus_set()


def main():
    root = tk.Tk()
    NumberRangeAnalyzer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
