from manim import *



class tangentcurve2(Scene):
    def construct(self):
        plane = NumberPlane(
            x_range=(-3, 10,PI/2),
            y_range=(-4, 4),
            x_length=13,y_length=8,
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": True}
        )

        xaxlabel1 = MathTex("\\pi").next_to(plane.c2p(PI,0),DOWN)
        xaxlabel2 = MathTex("2\\pi").next_to(plane.c2p(2*PI,0),DOWN)
        xaxlabel3 = MathTex("3\\pi").next_to(plane.c2p(3*PI,0),DOWN)
        

        circle = Circle(radius=1, color=BLUE).move_to(plane.c2p(-2, 0))

        

        t=ValueTracker(-PI/2+0.1)
        dot1 = always_redraw(lambda :Dot(color=RED).move_to(plane.c2p(np.cos(t.get_value())-2,np.sin(t.get_value()))))
        dot2 = always_redraw(lambda:Dot(color=RED).move_to(plane.c2p(t.get_value(),np.tan(t.get_value()))))
        line = always_redraw(lambda:Line(plane.c2p(-2, 0), dot1.get_center(), color=YELLOW))
        curve= TracedPath(dot2.get_center,stroke_color=WHITE,stroke_width=3)
        

        


        # Add objects to the scene
        self.add(plane, circle, dot1, line)
        self.add(xaxlabel1,xaxlabel2,xaxlabel3)
        self.add(dot2)
        self.add(curve)
        self.wait(2)
        self.play(t.animate.set_value(10),run_time=20,rate_func=linear)
        self.wait(2)




