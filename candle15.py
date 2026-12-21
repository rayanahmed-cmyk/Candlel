import tkinter as tk
import time, math

# الصق الكلمات بين علامات التنصيص، كل جملة في سطر
TEXT = """
عيد ميلادك يا أحلى عيد ليله سعيده و فرح جديد
"""

W, H = 420, 740
GOLD = "#ffe3b0"

root = tk.Tk()
root.title("15")
c = tk.Canvas(root, width=W, height=H, bg="black", highlightthickness=0)
c.pack()

lines = [l.strip() for l in TEXT.splitlines() if l.strip()]
size = max(8, min(14, 330 // (len(lines) * 2)))

# أماكن النقاط اللي ترسم الرقم 15
ONE = ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."]
FIVE = ["#####", "#....", "#....", "####.", "....#", "....#", "#...#", ".###."]
targets = [(40 + col * 33, 90 + row * 45)
           for row in range(8)
           for col, ch in enumerate(ONE[row] + "." + FIVE[row]) if ch == "#"]

words = [(w, i) for i, l in enumerate(lines) for w in l.split()]
items = []
for n in range(max(len(words), len(targets))):
    word, row = words[n % len(words)]
    y = 40 + row * size * 2.4
    items.append({"word": word, "row": row, "x": W / 2, "y": y,
                  "t": targets[n % len(targets)], "extra": n >= len(words)})

# ترتيب كلمات كل سطر من اليمين لليسار
for row in range(len(lines)):
    group = [it for it in items if it["row"] == row and not it["extra"]]
    widths = []
    for it in group:
        tmp = c.create_text(0, 0, text=it["word"], font=("Arial", size))
        box = c.bbox(tmp)
        widths.append(box[2] - box[0] + 6)
        c.delete(tmp)
    x = W / 2 + sum(widths) / 2
    for it, width in zip(group, widths):
        it["x"] = x - width / 2
        x -= width

start = time.time()


def candle(t):
    lit = max(0, min(1, (t - 2) / 2))
    if t < 1:
        return
    c.create_rectangle(192, 610, 228, 720, fill="#d9c6a0", width=0)
    c.create_line(210, 600, 210, 610, fill="gray", width=2)
    if lit:
        h = 45 * lit
        s = math.sin(t * 8) * 4
        c.create_polygon(210 + s, 600 - h, 224, 595, 210, 608, 196, 595,
                         fill="#ff8a1f", smooth=True)
        c.create_polygon(210 + s / 2, 604 - h / 2, 217, 598, 210, 606, 203, 598,
                         fill="#fff2b0", smooth=True)


def frame():
    t = time.time() - start
    c.delete("all")
    candle(t)
    gather = 4.5 + len(lines) * 1.2 + 2
    m = max(0, min(1, (t - gather) / 3))
    m = m * m * (3 - 2 * m)
    for it in items:
        visible = m > 0 if it["extra"] else t > 4.5 + it["row"] * 1.2
        if visible:
            tx, ty = it["t"]
            x = it["x"] + (tx - it["x"]) * m
            y = it["y"] + (ty - it["y"]) * m
            fs = round(size + (9 - size) * m)
            c.create_text(x, y, text=it["word"], fill=GOLD, font=("Arial", fs))
    root.after(33, frame)


frame()
root.mainloop()
