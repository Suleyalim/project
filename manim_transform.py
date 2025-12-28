from manim import *

class SquareToCircle(Scene):
    def construct(self):
        purple_square = Square(color=PURPLE, fill_opacity=0.5)
        self.play(DrawBorderThenFill(purple_square))
        blue_circle = Circle(color=BLUE, fill_opacity=0.5)
        self.play(ReplacementTransform(purple_square, blue_circle))
        self.play(Indicate(blue_circle))
        self.play(FadeOut(blue_circle))