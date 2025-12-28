from manim import * 

class SecondExample(Scene):
    def construct(self):
        ax = Axes(x_range=(-5,5), y_range=(-5,5))
        curve = ax.plot(lambda x: (x+2)*x*(x-2)/2, color = BLUE)
        area = ax.get_area(curve, x_range=(-2,0))
        area2 = ax.get_area(curve, x_range=(0,2))
        self.play(Create(ax))
        self.play(Create(curve), runtime=3)
        self.play(FadeIn(area), FadeIn(area2))
        self.wait(2)


        