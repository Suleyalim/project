from manim import *

class SineCurve(Scene):
    def construct(self):
        # Create a coordinate plane
        plane = NumberPlane(
            x_range=(-4, 4, 1),
            y_range=(-3, 3, 1),
            x_length=8, y_length=6,
            x_axis_config={"include_numbers": True},
            y_axis_config={"include_numbers": True}
        )

        # Circle representing the sine curve
        circle = Circle(radius=1, color=BLUE).move_to(plane.c2p(0, 0))

        # Value tracker for time
        t = ValueTracker(0)
        # Dot representing the point on the circle
        dot1 = always_redraw(lambda: Dot(color=RED).move_to(plane.c2p(np.sin(t.get_value()), np.cos(t.get_value()))))
        # Dot representing the point on the sine curve
        dot2 = always_redraw(lambda: Dot(color=RED).move_to(plane.c2p(np.arcsin(np.cos(t.get_value())), t.get_value())))
        # Line from the center of the circle to the point on the circle
        line = always_redraw(lambda: Line(plane.c2p(0, 0), dot1.get_center(), color=YELLOW))
        # Line connecting the two dots
        line2 = always_redraw(lambda: Line(dot1.get_center(), dot2.get_center(), color=ORANGE))
        # Traced path of the point on the sine curve
        curve = TracedPath(dot2.get_center, stroke_color=WHITE, stroke_width=3)

        # Add objects to the scene
        self.add(plane, circle, dot1, line, line2)
        self.add(dot2)
        self.add(curve)
        self.wait(2)
        self.play(t.animate.set_value(10), run_time=20, rate_func=linear)
        self.wait(2)
