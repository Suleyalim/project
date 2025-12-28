from manim import *

class sinecurve2(Scene):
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

        

        t=ValueTracker(0)
        dot1 = always_redraw(lambda :Dot(color=RED).move_to(plane.c2p(np.cos(t.get_value())-2,np.sin(t.get_value())))) #çemberi gezen nokta
        dot2 = always_redraw(lambda:Dot(color=RED).move_to(plane.c2p(t.get_value(),np.sin(t.get_value())))) #sincurve
        line = always_redraw(lambda:Line(plane.c2p(-2, 0), dot1.get_center(), color=YELLOW)) #çemberin merkezinden dot1'e bir line
        line2 = always_redraw(lambda:Line(dot1.get_center(),dot2.get_center(), color=ORANGE)) #dot1 ve dot2'yi birbirine bağlayan line
        curve= TracedPath(dot2.get_center,stroke_color=WHITE,stroke_width=3)
        # TracedPath, bir noktanın izlediği yolu izlemek için 

        


        # Add objects to the scene
        self.add(plane, circle, dot1, line,line2)
        self.add(xaxlabel1,xaxlabel2,xaxlabel3)
        self.add(dot2)
        self.add(curve)
        self.wait(2)
        self.play(t.animate.set_value(10),run_time=20,rate_func=linear)
        self.wait(2)




