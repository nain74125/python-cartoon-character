# 🐼 Kung Fu Panda — Python Turtle Drawing

A small, dependency-free Python script that paints a stylized **Kung Fu Panda** using the built-in `turtle` graphics module. Everything is drawn procedurally with circles, arcs, and simple polygons — no image files required.

---

## 📖 Description

The script defines a `KungFuPanda` class that builds the panda layer by layer: ears, arms, feet, torso, belly, head, shorts, sash, eye patches, eyes, nose, and mouth. Each part is a reusable method, so the drawing is easy to read, tweak, and extend.

The panda is drawn in a fixed order (back-to-front) so that later shapes correctly overlap earlier ones — for example, the white belly is drawn on top of the black torso, and the head covers the top of the body.

---

## ✅ Requirements

- **Python 3** (any recent version)
- **Tkinter** — ships with standard Python on Windows/macOS. On Linux you may need to install it:

```bash
sudo apt install python3-tk
```

No third-party packages are needed.

---

## 🚀 Installation & Running

1. Save the script as `kung_fu_panda.py` (the current filename has a `.txt` extension — rename it to `.py`).
2. Run it:

```bash
python3 kung_fu_panda.py
```

A window titled **"Kung Fu Panda"** opens and the panda is drawn automatically. Keep the window open when the drawing finishes (`turtle.mainloop()` holds it on screen).

---

## 🎨 What Gets Drawn

| Order | Method | Color | Description |
|-------|--------|-------|-------------|
| 1 | `leftEar` / `rightEar` | `#1C1C1C` | Two round black ears |
| 2 | `leftArm` / `rightArm` | `#1C1C1C` | Round black arms/paws |
| 3 | `leftFoot` / `rightFoot` | `#1C1C1C` + `#8B7355` | Black feet with tan paw pads |
| 4 | `torsoBase` | `#1C1C1C` | Large black body circle |
| 5 | `belly` | `#FFFFFF` | White belly circle |
| 6 | `head` | `#FFFFFF` | White head circle |
| 7 | `shorts` | `#8B5A2B` + `#F1C40F` | Brown shorts with gold trim |
| 8 | `sash` | `#C0392B` + `#F1C40F` | Red waist sash with gold edging and hanging tails |
| 9 | `drawPatch` ×2 | `#1C1C1C` | Signature black eye patches (spiral-style fill) |
| 10 | `leftEye` / `rightEye` | `#FFFFFF`, `#3B2314` | White eye + brown iris + white highlight |
| 11 | `nose` | `#1C1C1C` + `#555555` | Black nose with grey highlight |
| 12 | `mouth` | black pen | Curved smile |

---

## 🧩 Code Structure

```
kung_fu_panda.py
├── getPosition(x, y)        # module-level drag callback
├── class KungFuPanda
│   ├── __init__()           # creates turtle, sets pen size/speed, binds drag
│   ├── noTrace_goto(x, y)   # move without drawing a line
│   ├── leftEar / rightEar
│   ├── leftArm / rightArm
│   ├── leftFoot / rightFoot
│   ├── torsoBase()
│   ├── belly()
│   ├── head()
│   ├── shorts()
│   ├── sash()
│   ├── drawPatch(x, y, start_angle)
│   ├── leftEye / rightEye
│   ├── nose(x, y)
│   ├── mouth(x, y)
│   ├── body()               # calls all parts in the correct order
│   └── start()              # entry point for drawing
└── main()                   # sets up screen, creates panda, starts loop
```

### Key methods

- **`noTrace_goto(x, y)`** — lifts the pen, moves to `(x, y)`, and puts the pen back down. Used everywhere to reposition without leaving stray lines.
- **`drawPatch(x, y, start_angle)`** — draws the black eye patches using a loop that alternates between shrinking and growing the forward distance (`a -= 0.04` / `a += 0.04`) while turning 3° per step, producing a smooth spiral-like contour.
- **`body()`** — the orchestrator. Calls every part method in back-to-front order, then hides the turtle cursor with `t.hideturtle()`.
- **`getPosition(x, y)`** — registered with `t.ondrag(...)`; prints the turtle's coordinates while you drag it with the mouse (useful for debugging positions).

---

## 🛠 Customization

### Change colors
Colors are hard-coded as hex strings inside each method. For example, to make the sash blue:

```python
# in sash()
t.fillcolor('#1F6FEB')   # was '#C0392B'
```

### Change the drawing speed
In `__init__`:

```python
t.speed(9)   # 1 (slowest) … 10 (fastest, no animation), or 0
```

For an instant result, use `t.speed(0)` or `turtle.tracer(0)`.

### Move or resize a part
Most parts are drawn by passing a coordinate to the method. For example, to shift the head:

```python
# in head()
self.noTrace_goto(0, 10)   # change y to move it up/down
```

To change its size, adjust the `circle(88)` radius.

### Adjust the eye patches
Tweak the `a = 1.6` starting value or the `0.04` step inside `drawPatch()` to change their thickness and shape.

---

## ⚠️ Notes & Troubleshooting

- **"ModuleNotFoundError: No module named 'tkinter'"** → install `python3-tk` (see Requirements).
- **Dragging does nothing** → `ondrag` only works while the turtle cursor is visible and the window has focus; the script hides the cursor at the end of `body()`. Remove `t.hideturtle()` if you want to drag it around.
- **Drawing looks cut off** → increase the canvas size in `main()`:
  ```python
  turtle.screensize(800, 600)   # try (1000, 800)
  ```
- **Headless servers** → `turtle` needs a display; it will not run over plain SSH without X forwarding or a virtual framebuffer (e.g., `xvfb-run`).

---

## 📄 Full Source Code

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle


def getPosition(x, y):
    turtle.setx(x)
    turtle.sety(y)
    print(x, y)


class KungFuPanda:

    def __init__(self):
        self.t = turtle.Turtle()
        t = self.t
        t.pensize(3)
        t.speed(9)
        t.ondrag(getPosition)

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def leftEar(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(34)
        t.end_fill()

    def rightEar(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(34)
        t.end_fill()

    def leftArm(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(38)
        t.end_fill()

    def rightArm(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(38)
        t.end_fill()

    def leftFoot(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(32)
        t.end_fill()

        # Paw pad
        self.noTrace_goto(x + 14, y + 22)
        t.fillcolor('#8B7355')
        t.begin_fill()
        t.circle(12)
        t.end_fill()

    def rightFoot(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(32)
        t.end_fill()

        # Paw pad
        self.noTrace_goto(x + 14, y + 22)
        t.fillcolor('#8B7355')
        t.begin_fill()
        t.circle(12)
        t.end_fill()

    def torsoBase(self):
        t = self.t
        self.noTrace_goto(0, -73)
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(108)
        t.end_fill()

    def belly(self):
        t = self.t
        self.noTrace_goto(0, -81)
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(76)
        t.end_fill()

    def head(self):
        t = self.t
        self.noTrace_goto(0, 10)
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(88)
        t.end_fill()

    def shorts(self):
        t = self.t
        self.noTrace_goto(-105, -30)
        t.seth(270)
        t.fillcolor('#8B5A2B')
        t.begin_fill()
        t.fd(50)
        t.circle(105, 180)
        t.fd(50)
        t.goto(-105, -30)
        t.end_fill()

        # Shorts trim
        self.noTrace_goto(-105, -78)
        t.pencolor('#F1C40F')
        t.seth(0)
        t.circle(105, 12)
        self.noTrace_goto(-105, -78)
        t.seth(180)
        t.circle(-105, 12)
        t.pencolor('#000000')

    def sash(self):
        t = self.t
        # Main sash band
        self.noTrace_goto(-112, -35)
        t.seth(90)
        t.fillcolor('#C0392B')
        t.begin_fill()
        t.fd(25)
        t.seth(0)
        t.fd(224)
        t.seth(270)
        t.fd(25)
        t.seth(180)
        t.fd(224)
        t.end_fill()

        # Gold trim
        self.noTrace_goto(-112, -35)
        t.pencolor('#F1C40F')
        t.seth(0)
        t.fd(224)
        self.noTrace_goto(-112, -10)
        t.seth(0)
        t.fd(224)

        # Sash hanging tails
        self.noTrace_goto(108, -25)
        t.pencolor('#000000')
        t.fillcolor('#C0392B')
        t.begin_fill()
        t.seth(-70)
        t.fd(55)
        t.left(120)
        t.fd(18)
        t.right(140)
        t.fd(50)
        t.end_fill()

    def drawPatch(self, x, y, start_angle):
        t = self.t
        self.noTrace_goto(x, y)
        t.seth(start_angle)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        a = 1.6
        for i in range(120):
            if 0 <= i < 30 or 60 <= i < 90:
                a -= 0.04
                t.lt(3)
                t.fd(a)
            else:
                a += 0.04
                t.lt(3)
                t.fd(a)
        t.end_fill()

    def leftEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(x + 3, y + 6)
        t.fillcolor('#3B2314')
        t.begin_fill()
        t.circle(7)
        t.end_fill()

        self.noTrace_goto(x + 6, y + 13)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def rightEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(x - 3, y + 6)
        t.fillcolor('#3B2314')
        t.begin_fill()
        t.circle(7)
        t.end_fill()

        self.noTrace_goto(x - 6, y + 13)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def nose(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        # Nose highlight
        self.noTrace_goto(x + 4, y + 12)
        t.fillcolor('#555555')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def mouth(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.pensize(3)
        t.seth(-60)
        t.circle(28, 120)

    def body(self):
        t = self.t

        # Ears
        self.leftEar(-72, 131)
        self.rightEar(72, 131)

        # Arms
        self.leftArm(-135, -58)
        self.rightArm(135, -58)

        # Feet
        self.leftFoot(-65, -222)
        self.rightFoot(65, -222)

        # Torso & Belly
        self.torsoBase()
        self.belly()

        # Head
        self.head()

        # Shorts & Sash
        self.shorts()
        self.sash()

        # Eye patches
        self.drawPatch(-48, 102, 300)
        self.drawPatch(48, 102, 60)

        # Eyes
        self.leftEye(-40, 92)
        self.rightEye(40, 92)

        # Nose & Mouth
        self.nose(-10, 72)
        self.mouth(-28, 66)

        t.hideturtle()

    def start(self):
        self.body()


def main():
    print('Painting the Kung Fu Panda... ')
    turtle.screensize(800, 600)
    turtle.title('Kung Fu Panda')
    panda = KungFuPanda()
    panda.start()
    turtle.mainloop()


if __name__ == '__main__':
    main()
```

---

## 📄 License

Free to use, modify, and share for personal or educational purposes.

---

## 🙌 Credits

Inspired by the classic Python `turtle` drawing exercises. Kung Fu Panda is a trademark of DreamWorks Animation; this is an unofficial fan-made drawing.
