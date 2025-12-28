from manim import *



class tangentcurve1(Scene):
    def construct(self):
        plane = NumberPlane(
            x_range=(-3, 10,PI/2),
            y_range=(-5, 5),
            x_length=13,y_length=7,
            x_axis_config={"include_numbers": False},
            y_axis_config={"include_numbers": True}
        )

        

        circle = Circle(radius=1, color=BLUE)
        circle.move_to(plane.coords_to_point(-2, 0))

        dot = Dot(color=RED)
        dot.move_to(circle.point_from_proportion(0.75)) 

        line = Line(plane.coords_to_point(-2, 0), dot.get_center(), color=YELLOW)

        

        anim_dot1 = Rotating(dot, about_point=circle.get_center(), radians=PI/2+10,run_time=17.7,
                            rate_func=linear)
        anim_line1 = Rotating(line, about_point=circle.get_center(), radians=PI/2+10,run_time=17.7,
                             rate_func=linear)
        
        t=ValueTracker(-PI/2)
        dot2 = always_redraw(lambda:Dot(color=RED).move_to(
            plane.c2p(t.get_value(),np.tan (t.get_value()))))
        
        
        tan_graph = VGroup()
        approx_factor = 0.87
        for n in range(0,10):
            graph = plane.plot(lambda x :np.tan(x), 
                                    color = WHITE,
                                    x_range=[(-PI/2)*approx_factor+n*PI,(PI/2)*approx_factor+n*PI]
                                    )
            tan_graph += graph
        


        self.add(plane, circle, dot, line,dot2)
        self.play(Create(tan_graph,run_time=48),anim_dot1,anim_line1,rate_func=linear)
        self.wait(4)

        self.wait()








