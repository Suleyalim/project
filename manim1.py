from manim import *

class Hello(Scene):
    def construct(self):
        text = Text("abc")
        self.play(Write(text))
        self.wait(3)