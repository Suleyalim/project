from manim import *
import numpy as np

#MovingCameraScene, kameranın sahnede hareket etmesini gerektiren durumlar için kullanılır. (Bu sınıf, Scene sınıfından türetilmiştir ve Scene sınıfının tüm özelliklerini içerir.)

#Scene sınıfının aksine kamera konumu, animasyonlar sırasında belirli nesnelerin veya belirli bir bölgenin görüntülenmesini sağlamak için otomatik olarak ayarlanabilir.
#büyültme, küçültme, kaydırma, döndürme yapılabilir, geçişlerde de kullanılabilir
class limitofsine(MovingCameraScene): 
    def construct(self):
        self.camera.frame.save_state()
        plane = NumberPlane(x_range=[-2,6,PI/2],x_length=8,
                            y_range=[-3,3],y_length=6,
                            x_axis_config={"include_numbers": False},
                            ).shift(LEFT*2)
        
        
        text1 = MathTex("\displaystyle\lim_{x\\to 0} \dfrac{\sin x}{x}=1",color=BLUE).scale(3)

        xaxlabel1 = MathTex("\\pi").next_to(plane.c2p(PI,0),DOWN)
        xaxlabel2 = MathTex("\\frac{\\pi}{2}").next_to(plane.c2p(PI/2,0),DOWN)
        xaxlabel3 = MathTex("\\frac{3\\pi}{2}").next_to(plane.c2p(3*PI/2,0),DOWN)

        planeset=VGroup(plane,xaxlabel1,xaxlabel2,xaxlabel3)

#        xaxlabel21 = MathTex("\\pi").next_to(plane.c2p(PI,0),DOWN)
#        xaxlabel22 = MathTex("\\frac{\\pi}{2}").next_to(plane.c2p(PI/2,0),DOWN)
#        xaxlabel23 = MathTex("\\frac{3\\pi}{2}").next_to(plane.c2p(3*PI/2,0),DOWN)

        sinecurve1 = plane.plot(lambda x : np.sin(x), color=ORANGE)
        sinecurve1label = MathTex("y=\sin x",color=ORANGE).shift(plane.c2p(-1.3,0.5))
        x = plane.plot(lambda x : x,x_range=[-2,PI])
        xlabel =MathTex("y=x").shift(plane.c2p(3.5,2.5))
        x2 = plane.plot(lambda x: 2*x,x_range=[-1.5,1.5])
        x2label =MathTex("y=2x").shift(plane.c2p(2.5,2.5))
#        x3 = plane.plot(lambda x :x/2)
        tanx = plane.plot(lambda x:np.tan(x),x_range=[-1.25,1.25],color=YELLOW)
        tanxlabel=MathTex("y=\\tan x",color=YELLOW).shift(plane.c2p(-1.5,-3.4))
        sine2x = plane.plot(lambda x : np.sin(2*x),color=ORANGE)
        sine2xlabel = MathTex("y=\sin 2x",color=ORANGE).shift(plane.c2p(-1.5,1.6))

        cosx= plane.plot(lambda x:np.cos(x),color=ORANGE)
        cosxlabel = MathTex("y=\cos x",color=ORANGE).shift(plane.c2p(-1.5,1.6))
        x4 =plane.plot(lambda x:-x+PI,x_range=[0,6])
        x4label =MathTex("y=-x+\pi").shift(plane.c2p(2.2,2.7))
        x5 = plane.plot(lambda x:x-PI,x_range=[0,6])
        x5label = MathTex("y=x-\pi").shift(plane.c2p(PI,2,4))
        x6= plane.plot(lambda x: -2*x+PI,x_range=[0,PI])
        x6label = MathTex("y=-2x+\pi").shift(plane.c2p(PI,2,4))
        x7 = plane.plot(lambda x:-x+PI/2,x_range=[-PI/2,6-PI/2])
        x7label = MathTex("y=-x+\\frac{\pi}{2}").shift(plane.c2p(PI,2,4))        
        x8 = plane.plot(lambda x:x-PI/2,x_range=[-PI/2,6-PI/2])
        x8label = MathTex("y=x-\\frac{\pi}{2}").shift(plane.c2p(2,2.6))        
#        x9 = plane.plot(lambda x:-x+3*PI/2,x_range=[PI,6])

        cos3x = plane.plot(lambda x: np.cos(x),color=ORANGE)
        cos3xlabel= MathTex("y=cos 3x",color=ORANGE)
        func = plane.plot(lambda x:2*x-PI/3)
        funclabel =MathTex("y=2x-\\frac{\pi}{3}")



        text2 = MathTex("\displaystyle\lim_{x\\to 0} \dfrac{\sin x}{x}=1").scale(1).shift(RIGHT*4.5,UP*2)
        text3 = MathTex("\displaystyle\lim_{x\\to 0} \dfrac{\\tan x}{x}=1").scale(1).next_to(text2,DOWN*2)
        text4 = MathTex("\displaystyle\lim_{x\\to 0} \dfrac{\\tan x}{\sin x}=1").scale(1).next_to(text3,DOWN*2)
        text5 = MathTex("\displaystyle\lim_{x\\to \pi} \dfrac{\sin x}{-x+\pi}=1").scale(1).shift(RIGHT*4.5,UP*2)
        text6 = MathTex("\displaystyle\lim_{x\\to \pi} \dfrac{\sin x}{x-\pi}=-1").scale(1).shift(RIGHT*4.5,UP*2)
        text7 = MathTex("\displaystyle\lim_{x\\to 0} \dfrac{\sin 2x}{2x}=1").scale(1).shift(RIGHT*4.5,UP*2)
        text8 = MathTex("\displaystyle\lim_{x\\to \\frac{\pi}{2}} \dfrac{\sin 2x}{-2x+\pi}=1").scale(1).shift(RIGHT*4.5,UP*2)
        text9 = MathTex("\displaystyle\lim_{x\\to \\frac{\pi}{2}} \dfrac{\sin 2x}{-x+\\frac{\pi}{2}}=\dfrac{1}{2}").scale(1).shift(RIGHT*4.5,UP*2)
        text10 = MathTex("\displaystyle\lim_{x\\to \\frac{\pi}{2}} \dfrac{\cos x}{-x+\\frac{\pi}{2}}=1").scale(1).shift(RIGHT*4.5,UP*2)
        text11 = MathTex("\displaystyle\lim_{x\\to \\frac{\pi}{2}} \dfrac{\cos x}{x-\\frac{\pi}{2}}=-1").scale(1).shift(RIGHT*4.5,UP*2)




        dot1 = Dot(radius=0.1,color=PURE_RED).shift(plane.c2p(0,0))
        dot2 = Dot(radius=0.1,color=PURE_RED).shift(plane.c2p(PI,0))
        dot3 = Dot(radius=0.1,color=PURE_RED).shift(plane.c2p(PI/2,0))

        cos3x = plane.plot(lambda x: np.cos(3*x),color=ORANGE)
        cos3xlabel= MathTex("y=\cos 3x",color=ORANGE).shift(UP*1.3)
        func = plane.plot(lambda x:2*x-PI/3)
        funclabel =MathTex("y=2x-\\frac{\pi}{3}").shift(DOWN*3,LEFT*3)
        prob0 = MathTex("\displaystyle \lim_{x\\to \\frac{\pi}{6}} \\frac{\cos 3x}{2x-\\frac{\pi}{3}}=\ ?").scale(3)
        prob01 = MathTex("\displaystyle \lim_{x\\to \\frac{\pi}{6}} \\frac{\cos 3x}{2x-\\frac{\pi}{3}}=\ ?").shift(UP*2,RIGHT*4.5)
        prob02 = MathTex("\displaystyle \lim_{x\\to \\frac{\pi}{6}} \\frac{\cos 3x}{2x-\\frac{\pi}{3}}=-\\frac{3}{2}").next_to(prob01,DOWN*2)


        prob1 = MathTex("\displaystyle \lim_{x\\to \\frac{\pi}{6}} \\frac{\cos 3x}{2x-\\frac{\pi}{3}}")
        prob2 = MathTex("\ \ =\displaystyle \lim_{x\\to \\frac{\pi}{6}} \\frac{\cos 3x}{2(x-\\frac{\pi}{6})}")
        prob3 = MathTex("\ \ =\displaystyle \lim_{t\\to 0} \dfrac{\cos 3(t+\\frac{\pi}{6})}{2t}")
        prob4 = MathTex("\ \ =\displaystyle \lim_{t\\to 0} \dfrac{\cos (3t+\\frac{\pi}{2})}{2t}")
        prob5 = MathTex("\ \ =\displaystyle \lim_{t\\to 0} \dfrac{-\sin 3t}{2t}")
        prob6 = MathTex("\ \ =\displaystyle \lim_{t\\to 0} (-\\frac{3}{2})\dfrac{\sin 3t}{3t}")
        prob7 = MathTex("\ \ = -\dfrac{3}{2}")

       
        probgroup =VGroup(prob1,prob2,prob3,prob4).arrange(DOWN).shift(UP*1,LEFT*4)
        probgroup2=VGroup(prob5,prob6,prob7).arrange(DOWN).shift(UP*1,RIGHT*2)


        self.play(Write(text1),run_time=5)
        self.wait(8)
        self.remove(text1)
        self.play(Create(planeset))
        self.wait(2)
        self.play(Create(sinecurve1),Write(sinecurve1label))
        self.add(dot1)
        self.wait(5)
        self.play(Create(x),Write(xlabel))
        self.wait(5)
        self.play(Write(text2),run_time=3)
        self.wait(5)
        self.play(Create(tanx),Write(tanxlabel))
        self.wait(5)
        self.play(Write(text3),run_time=3)
        self.wait(5)
        self.play(Write(text4),run_time=3)
        self.wait(5)
        self.remove(tanx,tanxlabel,x,xlabel,dot1,text2,text3,text4)
        self.wait(5)
        self.add(dot2)
        self.wait(5)
        self.play(Create(x4),Write(x4label))
        self.wait(5)
        self.play(Write(text5),run_time=3)
        self.wait(5)        
        self.remove(x4,x4label,text5)
        self.wait(5)
        self.play(Create(x5),Write(x5label))
        self.wait(5)
        self.play(Write(text6),run_time=3)
        self.wait(5)
        self.remove(x5,x5label,sinecurve1,sinecurve1label,dot2,text6)
        self.wait(5)
        self.play(Create(sine2x),Write(sine2xlabel))
        self.add(dot1)
        self.wait(5)
        self.play(Create(x2),Write(x2label))
        self.wait(5)
        self.play(Write(text7),run_time=3)
        self.wait(5)
        self.remove(x2,x2label,dot1,text7)
        self.add(dot3)
        self.wait(5)
        self.play(Create(x6),Write(x6label))
        self.wait(5)
        self.play(Write(text8),run_time=3)
        self.wait(5)
        self.remove(x6,x6label,text8)
        self.wait(5)
        self.play(Create(x7),Write(x7label))
        self.wait(5)
        self.play(Write(text9),run_time=3)
        self.wait(5)
        self.remove(sine2x,sine2xlabel,x7,x7label,dot3,text9)
        self.wait(5)
        self.play(Create(cosx),Write(cosxlabel))
        self.add(dot3)
        self.wait(5)
        self.play(Create(x7),Write(x7label))
        self.wait(5)
        self.play(Write(text10),run_time=3)
        self.wait(5)
        self.remove(x7,x7label,text10)
        self.wait(5)
        self.play(Create(x8),Write(x8label))
        self.wait(5)
        self.play(Write(text11),run_time=3)
        self.wait(5)
        self.remove(x8,x8label,dot3,text11,cosx,cosxlabel,planeset)
        self.wait(5)

        self.play(Write(prob0))
        self.wait(6)
        self.play(Transform(prob0,prob01))
        self.wait(3)
        self.play(Create(plane))
        self.wait(3)
        self.play(Create(cos3x),Write(cos3xlabel))
        self.wait(3)
        self.play(Create(func),Write(funclabel))
        self.wait(6)
        self.play(Write(prob02))
        self.wait(5)
        self.remove(plane,cos3x,cos3xlabel,func,funclabel,prob0,prob01,prob02)
        self.wait(5)

        self.play(Write(probgroup))
        self.wait(5)
        self.play(Write(probgroup2))
        self.wait(5)
        self.play(FadeOut(probgroup,probgroup2))
        self.wait(5)
        



