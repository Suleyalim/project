# Visualization of Mathematics with Animations

This repository focuses on **visualizing mathematical models using Python and Manim**.  
The aim is to build intuition for abstract concepts through clear and minimal animations.

---

## 🎯 Focus

- Mathematical models and structures  
- Visual explanations using **Manim (Python)**  
- 2D and **3D mathematical animations**

---

## 📌 Example: Euler’s Number (e) — 3D Spiral

One of the example animations visualizes **Euler’s number (e)** using a **3D spiral representation**.

The animation connects exponential growth and rotation in 3D space, illustrating how Euler’s number naturally appears in continuous growth and complex motion.

> The Euler animation is implemented in `euler/threed_spiral.py` and includes a **3D spiral scene**.

---

## 🛠️ Requirements

- Python 3.8+
- Manim (Community Edition)
- NumPy

---

## ▶️ Running an Animation

```bash
manim -pql euler/threed_spiral.py ThreeDSpiral
