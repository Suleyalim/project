from manim import *

class kubun4(Scene):
    def construct(self):
            axes = (Axes (
                 x_range = [-0.4,1.7,1], 
                 x_length = 10,          
                 y_range = [-0.5,2.8,1], 
                 y_length = 7,           
                 tips=True,              
                 axis_config={"color":WHITE,
                         "tip_height":0.3,
                         "tip_width":0.2}, 
                )).shift(RIGHT*2)
            labels = axes.get_axis_labels(x_label="x",y_label="y")
            
            func1 = axes.plot(lambda x:
                               ((1.5*x+1)*(1.5*x-1)*1.5*x)/2 + 1,
                               x_range=[-0.4,1.15],
                               color=BLUE,
                               )
            
            funclabel = axes.get_graph_label(
                 func1, "y=f(x)", x_val=0.8, direction=UP *8
                 )
            
            area1 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,3], 
                                   dx=1/10, 
                                   input_sample_type='left', 
                                   stroke_width=1, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            

            area2 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,3], 
                                   dx=1/100, 
                                   input_sample_type='left', 
                                   stroke_width=1, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            area3 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,3], 
                                   dx=1/1000, 
                                   input_sample_type='left', 
                                   stroke_width=0.1, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            area4 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,3], 
                                   dx=1/10000, 
                                   input_sample_type='left', 
                                   stroke_width=0, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            area5 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,3], 
                                   dx=1/10000, 
                                   input_sample_type='left', 
                                   stroke_width=0, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            area6 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,2], 
                                   dx=1/10000, 
                                   input_sample_type='left', 
                                   stroke_width=0, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            area7 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,1.1], 
                                   dx=1/10000, 
                                   input_sample_type='left', 
                                   stroke_width=0, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            area8 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,1.01], 
                                   dx=1/10000, 
                                   input_sample_type='left', 
                                   stroke_width=0, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            area9 = axes.get_riemann_rectangles(func1, 
                                   x_range=[0,1.001], 
                                   dx=1/10000, 
                                   input_sample_type='left', 
                                   stroke_width=0, 
                                   stroke_color=None, 
                                   fill_opacity=1, 
                                   color=(TEAL, BLUE_B, DARK_BLUE),
                                   show_signed_area=True, 
                                   bounded_graph=None, 
                                   blend=False, 
                                   width_scale_factor=1.001
                                   )
            
            text = MathTex("\\frac{1}{n} \displaystyle \sum_{k=1}^{n+10^6} f \left( \\frac{k}{n} \\right)").to_edge(UL)
            text1 = MathTex("n=10").next_to(text,DOWN*2)
            text2 = MathTex("n=100").next_to(text,DOWN*2)
            text3 = MathTex("n=1000").next_to(text,DOWN*2)
            text4 = MathTex("n=10000").next_to(text,DOWN*2)
            text5 = MathTex("n=100000").next_to(text,DOWN*2)
            text6 = MathTex("n=1000000").next_to(text,DOWN*2)
            text7 = MathTex("n=10000000").next_to(text,DOWN*2)
            text8 = MathTex("n=100000000").next_to(text,DOWN*2)
            text9 = MathTex("n=1000000000").next_to(text,DOWN*2)
            

            self.play(Create(axes),Create(labels))
            self.play(Create(func1))
            self.add(funclabel)
            self.play(Write(text))
            self.play(Create(area1),Write(text1))
            self.wait(2)
            self.play(ReplacementTransform(area1,area2),ReplacementTransform(text1,text2))
            self.wait(2)
            self.play(ReplacementTransform(area2,area3),ReplacementTransform(text2,text3))
            self.wait(2)
            self.play(ReplacementTransform(area3,area4),ReplacementTransform(text3,text4))
            self.wait(2)
            self.play(ReplacementTransform(area4,area5),ReplacementTransform(text4,text5))
            self.wait(2)
            self.play(ReplacementTransform(area5,area6),ReplacementTransform(text5,text6))
            self.wait(2)
            self.play(ReplacementTransform(area6,area7),ReplacementTransform(text6,text7))
            self.wait(2)
            self.play(ReplacementTransform(area7,area8),ReplacementTransform(text7,text8))
            self.wait(2)
            self.play(ReplacementTransform(area8,area9),ReplacementTransform(text8,text9))
            self.wait(5)



