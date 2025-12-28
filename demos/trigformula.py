from manim import *

class trigformula(Scene):
    def construct(self):
        axes = Axes( x_range=[-1.5,1.5],x_length=6,y_range=[-1.5,1.5],y_length=6,
                    axis_config={"include_ticks":False,
                         "include_tip":True,
                         "color":WHITE,
                         "tip_height":0.3,
                         "tip_width":0.2} 
                    ).shift(LEFT*2.5)
                         
        
        axes_labels = axes.get_axis_labels(
            x_label="x", 
            y_label="y" 
            )
        
        circ = axes.plot_implicit_curve(lambda x, y: x**2+y**2-1)
        
        radilabel1 = Tex("1").shift(axes.c2p(1.15,0.15))
        radilabel2 = Tex("1").shift(axes.c2p(0.15,1.15))
        radilabel3 = Tex("$-1$").shift(axes.c2p(-1.2,0.15))
        radilabel4 = Tex("$-1$").shift(axes.c2p(0.2,-1.15))

        radilabels = VGroup(radilabel1,radilabel2,radilabel3,radilabel4)

    
    
        dot = Dot(radius=0.1).move_to(axes.c2p(np.cos(PI/6),np.sin(PI/6)))
        line = Line(axes.c2p(0,0),axes.c2p(np.cos(PI/6),np.sin(PI/6)),color=YELLOW) 
        vline = Line(axes.c2p(np.cos(PI/6),0),axes.c2p(np.cos(PI/6),np.sin(PI/6)),color=PURE_RED,stroke_width=6)
        hline = Line(axes.c2p(np.cos(PI/6),0),axes.c2p(0,0),color=BLUE,stroke_width=6)
        hideline = Line(axes.c2p(0,0),axes.c2p(1,-0.0001))    
        angle = Angle(hideline,line) 
        anglelabel = MathTex("\\theta").move_to(Angle(
                hideline, line, radius=0.5 + 3 * SMALL_BUFF, other_angle=False
            ).point_from_proportion(0.5))
        pointlabel = Tex("$(\cos \\theta, \sin \\theta)$",font_size=35).shift(axes.c2p(1.6,0.5))
       
        group0 = VGroup(line,vline,hline,angle,dot,anglelabel,pointlabel)


        dot1 = Dot(radius=0.1).move_to(axes.c2p(np.cos(PI/3),np.sin(PI/3)))
        line1 = Line(axes.c2p(0,0),axes.c2p(np.cos(PI/3),np.sin(PI/3)),color=YELLOW) 
        hline1 =Line(axes.c2p(0,np.sin(PI/3)),axes.c2p(np.cos(PI/3),np.sin(PI/3)),color=PURE_RED,stroke_width=6)
        vline1 =Line(axes.c2p(0,np.sin(PI/3)),axes.c2p(0,0),color=BLUE,stroke_width=6)
        hideline1 = Line(axes.c2p(0,0),axes.c2p(0,1))    
        angle1 = Angle(line1,hideline1) 
        anglelabel1 = MathTex("\\theta").move_to(axes.c2p(0.1,0.4))
        pointlabel1 = Tex("$(\cos (90^{\circ}-\\theta), \sin (90^{\circ}-\\theta))$",font_size=35).shift(axes.c2p(1.5,1.1))

        group1 = VGroup(line1,vline1,hline1,angle1,dot1,anglelabel1,pointlabel1)


        dot2 = Dot(radius=0.1).move_to(axes.c2p(np.cos(2*PI/3),np.sin(2*PI/3)))
        line2 = Line(axes.c2p(0,0),axes.c2p(np.cos(2*PI/3),np.sin(2*PI/3)),color=YELLOW) 
        vline2 =Line(axes.c2p(np.cos(2*PI/3),0),axes.c2p(np.cos(2*PI/3),np.sin(2*PI/3)),color=BLUE,stroke_width=6)
        hline2 =Line(axes.c2p(np.cos(2*PI/3),0),axes.c2p(0,0),color=PURE_RED,stroke_width=6)
        hideline2 = Line(axes.c2p(0,0),axes.c2p(0,1))    
        angle2 = Angle(hideline2,line2) 
        anglelabel2 = MathTex("\\theta").move_to(axes.c2p(-0.1,0.4))
        pointlabel2 = Tex("$(\cos (90^{\circ}+\\theta), \sin (90^{\circ}+\\theta))$",font_size=35).shift(axes.c2p(-1.15,1.2))

        group2 = VGroup(line2,vline2,hline2,angle2,dot2,anglelabel2,pointlabel2)




        dot3 = Dot(radius=0.1).move_to(axes.c2p(np.cos(5*PI/6),np.sin(5*PI/6)))
        line3 = Line(axes.c2p(0,0),axes.c2p(np.cos(5*PI/6),np.sin(5*PI/6)),color=YELLOW) 
        vline3 =Line(axes.c2p(np.cos(5*PI/6),0),axes.c2p(np.cos(5*PI/6),np.sin(5*PI/6)),color=PURE_RED,stroke_width=6)
        hline3 =Line(axes.c2p(np.cos(5*PI/6),0),axes.c2p(0,0),color=BLUE,stroke_width=6)
        hideline3 = Line(axes.c2p(0,0),axes.c2p(-1,0))    
        angle3 = Angle(line3,hideline3) 
        anglelabel3 = MathTex("\\theta").move_to(axes.c2p(-0.45,0.1))
        pointlabel3 = Tex("$(\cos (180^{\circ}-\\theta), \sin (180^{\circ}-\\theta))$",font_size=30).shift(axes.c2p(-1.15,1.2))

        group3 = VGroup(line3,vline3,hline3,angle3,dot3,anglelabel3,pointlabel3)




        dot4 = Dot(radius=0.1).move_to(axes.c2p(np.cos(7*PI/6),np.sin(7*PI/6)))
        line4 = Line(axes.c2p(0,0),axes.c2p(np.cos(7*PI/6),np.sin(7*PI/6)),color=YELLOW) 
        vline4 =Line(axes.c2p(np.cos(7*PI/6),0),axes.c2p(np.cos(7*PI/6),np.sin(7*PI/6)),color=PURE_RED,stroke_width=6)
        hline4 =Line(axes.c2p(np.cos(7*PI/6),0),axes.c2p(0,0),color=BLUE,stroke_width=6)
        hideline4 = Line(axes.c2p(0,0),axes.c2p(-1,0))    
        angle4 = Angle(hideline4,line4) 
        anglelabel4 = MathTex("\\theta").move_to(axes.c2p(-0.45,-0.15))
        pointlabel4 = Tex("$(\cos (180^{\circ}+\\theta), \sin (180^{\circ}+\\theta))$",font_size=30).shift(axes.c2p(-1.15,-1.2))

        group4 = VGroup(line4,vline4,hline4,angle4,dot4,anglelabel4,pointlabel4)

        dot5 = Dot(radius=0.1).move_to(axes.c2p(np.cos(8*PI/6),np.sin(8*PI/6)))
        line5 = Line(axes.c2p(0,0),axes.c2p(np.cos(8*PI/6),np.sin(8*PI/6)),color=YELLOW) 
        vline5 =Line(axes.c2p(np.cos(8*PI/6),0),axes.c2p(np.cos(8*PI/6),np.sin(8*PI/6)),color=BLUE,stroke_width=6)
        hline5 =Line(axes.c2p(np.cos(8*PI/6),0),axes.c2p(0,0),color=PURE_RED,stroke_width=6)
        hideline5 = Line(axes.c2p(0,0),axes.c2p(0,-1))    
        angle5 = Angle(line5,hideline5) 
        anglelabel5 = MathTex("\\theta").move_to(axes.c2p(-0.1,-0.4))
        pointlabel5 = Tex("$(\cos (270^{\circ}-\\theta), \sin (270^{\circ}-\\theta))$",font_size=30).shift(axes.c2p(-1.15,-1.2))

        group5 = VGroup(line5,vline5,hline5,angle5,dot5,anglelabel5,pointlabel5)

        dot6 = Dot(radius=0.1).move_to(axes.c2p(np.cos(10*PI/6),np.sin(10*PI/6)))
        line6 = Line(axes.c2p(0,0),axes.c2p(np.cos(10*PI/6),np.sin(10*PI/6)),color=YELLOW) 
        vline6 =Line(axes.c2p(0,np.sin(10*PI/6)),axes.c2p(0,0),color=BLUE,stroke_width=6)
        hline6 =Line(axes.c2p(np.cos(10*PI/6),np.sin(10*PI/6)),axes.c2p(0,np.sin(10*PI/6)),color=PURE_RED,stroke_width=6)
        hideline6 = Line(axes.c2p(0,0),axes.c2p(0,-1))    
        angle6 = Angle(hideline6,line6) 
        anglelabel6 = MathTex("\\theta").move_to(axes.c2p(0.1,-0.4))
        pointlabel6 = Tex("$(\cos (270^{\circ}+\\theta), \sin (270^{\circ}+\\theta))$",font_size=30).shift(axes.c2p(1.7,-1.1))

        group6 = VGroup(line6,vline6,hline6,angle6,dot6,anglelabel6,pointlabel6)



        dot7 = Dot(radius=0.1).move_to(axes.c2p(np.cos(11*PI/6),np.sin(11*PI/6)))
        line7 = Line(axes.c2p(0,0),axes.c2p(np.cos(11*PI/6),np.sin(11*PI/6)),color=YELLOW) 
        vline7 =Line(axes.c2p(np.cos(11*PI/6),0),axes.c2p(np.cos(11*PI/6),np.sin(11*PI/6)),color=PURE_RED,stroke_width=6)
        hline7 =Line(axes.c2p(np.cos(11*PI/6),0),axes.c2p(0,0),color=BLUE,stroke_width=6)
        hideline7 = Line(axes.c2p(0,0),axes.c2p(1,0))    
        angle7 = Angle(line7,hideline7) 
        anglelabel7 = MathTex("\\theta").move_to(axes.c2p(0.4,-0.1))
        pointlabel7 = Tex("$(\cos (360^{\circ}-\\theta), \sin (360^{\circ}-\\theta))$",font_size=30).shift(axes.c2p(1.7,-1.1))

        group7 = VGroup(line7,vline7,hline7,angle7,dot7,pointlabel7,anglelabel7)







                                                               




        coslabel = MathTex("\cos \\theta=",color=BLUE).shift(UP*1,RIGHT*3.6)
        sinlabel = MathTex("\sin \\theta=",color=PURE_RED).next_to(coslabel,DOWN*3)
        tanlabel = MathTex("\\tan \\theta=",color=YELLOW).next_to(sinlabel,DOWN*3)

        defcoslabel = Text("青の長さ",color=BLUE,font_size=38).next_to(coslabel,RIGHT)
        defsinlabel = Text("赤の長さ",color=PURE_RED,font_size=38).next_to(sinlabel,RIGHT)
        deftanlabel = Text("傾き",color=YELLOW,font_size=38).next_to(tanlabel,RIGHT)


        coslabel1 = MathTex("\cos (90^{\circ} -\\theta)=",font_size=40).shift(UP*1,RIGHT*3.7)
        sinlabel1 = MathTex("\sin (90^{\circ}-\\theta)=",font_size=40).next_to(coslabel1,DOWN*3)
        tanlabel1 = MathTex("\\tan (90^{\circ} -\\theta)=",font_size=40).next_to(sinlabel1,DOWN*3)

        defcoslabel1 = MathTex("\sin \\theta",color=PURE_RED,font_size=40).next_to(coslabel1,RIGHT)
        defsinlabel1 = MathTex("\cos \\theta",color=BLUE,font_size=40).next_to(sinlabel1,RIGHT)
        deftanlabel1 = MathTex("\\dfrac{1}{\\tan \\theta}",color=YELLOW,font_size=40).next_to(tanlabel1,RIGHT)


        coslabel2 = MathTex("\cos (90^{\circ} +\\theta)=",font_size=40).shift(UP*1,RIGHT*3.7)
        sinlabel2 = MathTex("\sin (90^{\circ} +\\theta)=",font_size=40).next_to(coslabel2,DOWN*3)
        tanlabel2 = MathTex("\\tan (90^{\circ} +\\theta)=",font_size=40).next_to(sinlabel2,DOWN*3)

        defcoslabel2 = MathTex("-\sin \\theta",color=PURE_RED,font_size=40).next_to(coslabel2,RIGHT)
        defsinlabel2 = MathTex("\cos \\theta",color=BLUE,font_size=40).next_to(sinlabel2,RIGHT)
        deftanlabel2 = MathTex("-\\frac{1}{\\tan \\theta}",color=YELLOW,font_size=40).next_to(tanlabel2,RIGHT)


        coslabel3 = MathTex("\cos (180^{\circ}-\\theta)=",font_size=40).shift(UP*2,RIGHT*3.7)
        sinlabel3 = MathTex("\sin (180^{\circ}-\\theta)=",font_size=40).next_to(coslabel3,DOWN*3)
        tanlabel3 = MathTex("\\tan (180^{\circ}-\\theta)=",font_size=40).next_to(sinlabel3,DOWN*3)


        defcoslabel3 = MathTex("-\cos \\theta",color=BLUE,font_size=40).next_to(coslabel3,RIGHT)
        defsinlabel3 = MathTex("\sin \\theta",color=PURE_RED,font_size=40).next_to(sinlabel3,RIGHT)
        deftanlabel3 = MathTex("-\\tan \\theta",color=YELLOW,font_size=40).next_to(tanlabel3,RIGHT)

        coslabel4 = MathTex("\cos (180^{\circ} +\\theta)=",font_size=40).shift(UP*2,RIGHT*3.7)
        sinlabel4 = MathTex("\sin (180^{\circ} +\\theta)=",font_size=40).next_to(coslabel4,DOWN*3)
        tanlabel4 = MathTex("\\tan (180^{\circ}+\\theta)=",font_size=40).next_to(sinlabel4,DOWN*3)


        defcoslabel4 = MathTex("-\cos \\theta",color=BLUE,font_size=40).next_to(coslabel4,RIGHT)
        defsinlabel4 = MathTex("-\sin \\theta",color=PURE_RED,font_size=40).next_to(sinlabel4,RIGHT)
        deftanlabel4 = MathTex("\\tan \\theta",color=YELLOW,font_size=40).next_to(tanlabel4,RIGHT)


        coslabel5 = MathTex("\cos (270^{\circ}-\\theta)=",font_size=40).shift(UP*2,RIGHT*3.7)
        sinlabel5 = MathTex("\sin (270^{\circ}-\\theta)=",font_size=40).next_to(coslabel5,DOWN*3)
        tanlabel5 = MathTex("\\tan (270^{\circ}-\\theta)=",font_size=40).next_to(sinlabel5,DOWN*3)

        defcoslabel5 = MathTex("-\sin \\theta",color=PURE_RED,font_size=40).next_to(coslabel5,RIGHT)
        defsinlabel5 = MathTex("-\cos \\theta",color=BLUE,font_size=40).next_to(sinlabel5,RIGHT)
        deftanlabel5 = MathTex("\\frac{1}{\\tan \\theta}",color=YELLOW,font_size=40).next_to(tanlabel5,RIGHT)


        coslabel6 = MathTex("\cos (270^{\circ}+\\theta)=",font_size=40).shift(UP*2,RIGHT*3.7)
        sinlabel6 = MathTex("\sin (270^{\circ}+\\theta)=",font_size=40).next_to(coslabel6,DOWN*3)
        tanlabel6 = MathTex("\\tan (270^{\circ}+\\theta)=",font_size=40).next_to(sinlabel6,DOWN*3)

        defcoslabel6 = MathTex("\sin \\theta",color=PURE_RED,font_size=40).next_to(coslabel6,RIGHT)
        defsinlabel6 = MathTex("-\cos \\theta",color=BLUE,font_size=40).next_to(sinlabel6,RIGHT)
        deftanlabel6 = MathTex("-\\frac{1}{\\tan \\theta}",color=YELLOW,font_size=40).next_to(tanlabel6,RIGHT)


        coslabel7 = MathTex("\cos (360^{\circ}-\\theta)=",font_size=40).shift(UP*2,RIGHT*3.7)
        sinlabel7 = MathTex("\sin (360^{\circ}-\\theta)=",font_size=40).next_to(coslabel7,DOWN*3)
        tanlabel7 = MathTex("\\tan (360^{\circ}-\\theta)=",font_size=40).next_to(sinlabel7,DOWN*3)

        defcoslabel7 = MathTex("\cos \\theta",color=BLUE,font_size=40).next_to(coslabel7,RIGHT)
        defsinlabel7 = MathTex("-\sin \\theta",color=PURE_RED,font_size=40).next_to(sinlabel7,RIGHT)
        deftanlabel7 = MathTex("-\\tan \\theta",color=YELLOW,font_size=40).next_to(tanlabel7,RIGHT)


        


        defgroup = VGroup(coslabel,sinlabel,tanlabel,defcoslabel,defsinlabel,deftanlabel)
        defgroup1 = VGroup(coslabel1,sinlabel1,tanlabel1,defcoslabel1,defsinlabel1,deftanlabel1)
        defgroup2 = VGroup(coslabel2,sinlabel2,tanlabel2,defcoslabel2,defsinlabel2,deftanlabel2)
        defgroup3 = VGroup(coslabel3,sinlabel3,tanlabel3,defcoslabel3,defsinlabel3,deftanlabel3)
        defgroup4 = VGroup(coslabel4,sinlabel4,tanlabel4,defcoslabel4,defsinlabel4,deftanlabel4)
        defgroup5 = VGroup(coslabel5,sinlabel5,tanlabel5,defcoslabel5,defsinlabel5,deftanlabel5)
        defgroup6 = VGroup(coslabel6,sinlabel6,tanlabel6,defcoslabel6,defsinlabel6,deftanlabel6)
        defgroup7 = VGroup(coslabel7,sinlabel7,tanlabel7,defcoslabel7,defsinlabel7,deftanlabel7)

        self.wait(8)
        self.play(Create(axes),Create(axes_labels),Create(circ),Create(radilabels))
        self.wait(5)
        self.play(Create(group0))
        self.wait(5)
        self.add(defgroup)
        self.wait(10)
        self.remove(defgroup)
        self.wait(5)
        self.play(Create(group1))
        self.wait(10)
        self.play(Write(defgroup1),run_time=5)
        self.wait(10)
        self.remove(group1,defgroup1)
        self.wait(5)
        self.play(Create(group2))
        self.wait(10)
        self.play(Write(defgroup2),run_time=5)
        self.wait(10)
        self.remove(group2,defgroup2)
        self.wait(5)
        self.play(Create(group3))
        self.wait(10)
        self.play(Write(defgroup3),run_time=5)
        self.wait(10)
        self.remove(group3,defgroup3)
        self.wait(5)
        self.play(Create(group4))
        self.wait(10)
        self.play(Write(defgroup4),run_time=5)
        self.wait(10)
        self.remove(group4,defgroup4)
        self.wait(5)
        self.play(Create(group5))
        self.wait(10)
        self.play(Write(defgroup5),run_time=5)
        self.wait(10)
        self.remove(group5,defgroup5)
        self.wait(5)
        self.play(Create(group6))
        self.wait(10)
        self.play(Write(defgroup6),run_time=5)
        self.wait(10)
        self.remove(group6,defgroup6)
        self.wait(5)
        self.play(Create(group7),run_time=5)
        self.wait(10)
        self.play(Write(defgroup7))
        self.wait(10)
        self.remove(group7,defgroup7)
        self.wait(10)










