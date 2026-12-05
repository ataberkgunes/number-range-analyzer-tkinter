import tkinter as tk
from PIL import ImageGrab
from number_range_analyzer import NumberRangeAnalyzer
from number_analysis import find_primes

root = tk.Tk()
app = NumberRangeAnalyzer(root)
root.geometry("820x560+20+20")
app.start.set("1")
app.end.set("30")
app.run("Prime numbers", find_primes)
root.update_idletasks()
root.update()
assert app.count.get() == "10" and app.total.get() == "129"
x, y = root.winfo_rootx(), root.winfo_rooty()
image = ImageGrab.grab(bbox=(x, y, x + root.winfo_width(), y + root.winfo_height()))
assert image.getbbox() and len(image.getcolors(1000000)) > 10
image.save("docs/screenshot.png")
root.destroy()
