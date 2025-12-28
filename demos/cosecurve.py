from manim import *

class CosineCurve(Scene):
    def construct(self):
        # Create a coordinate plane
        plane = NumberPlane(
            x_range=(-3, 10, PI/2),
            y_range=(-4, 4),
            x_length=13, y_length=8,
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": True}
        )

        # Labels for x-axis
        xaxlabel1 = MathTex("\\frac{\\pi}{2}").next_to(plane.c2p(PI/2, 0), DOWN)
        xaxlabel2 = MathTex("\\frac{3\\pi}{2}").next_to(plane.c2p(3*PI/2, 0), DOWN)
        xaxlabel3 = MathTex("\\frac{5\\pi}{2}").next_to(plane.c2p(5*PI/2, 0), DOWN)


        # Circle representing the cosine curve
        circle = Circle(radius=1, color=BLUE).move_to(plane.c2p(-2, 0))

        # Value tracker for time
        t = ValueTracker(0)
        # Dot representing the point on the circle
        dot1 = always_redraw(lambda: Dot(color=RED).move_to(plane.c2p(np.cos(t.get_value())-2, np.sin(t.get_value()))))
        # Dot representing the point on the cosine curve
        dot2 = always_redraw(lambda: Dot(color=RED).move_to(plane.c2p(t.get_value(), np.cos(t.get_value()))))
        # Line from the center of the circle to the point on the circle
        line = always_redraw(lambda: Line(plane.c2p(-2, 0), dot1.get_center(), color=YELLOW))
        # Line connecting the two dots
        line2 = always_redraw(lambda: Line(dot1.get_center(), dot2.get_center(), color=ORANGE))
        # Traced path of the point on the cosine curve
        curve = TracedPath(dot2.get_center, stroke_color=WHITE, stroke_width=3)

        # Add objects to the scene
        self.add(plane, circle, dot1, line, line2)
        self.add(xaxlabel1, xaxlabel2, xaxlabel3)
        self.add(dot2)
        self.add(curve)
        self.wait(2)
        self.play(t.animate.set_value(10), run_time=20, rate_func=linear)
        self.wait(2)

