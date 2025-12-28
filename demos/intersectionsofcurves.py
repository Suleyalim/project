from manim import *

class twolineintersection(Scene):
    def construct(self):

        axes = Axes (x_range=[-7.111111,7.111111],
                      y_range=[-4,4],
                      x_length=14.222222,
                      y_length=8,
            axis_config={"include_ticks":False,
                         "include_tip":True,
                         "color":WHITE,
                         "tip_height":0.3,
                         "tip_width":0.2} 
            
            )
        
        axes_labels = axes.get_axis_labels(
            x_label="x", 
            y_label="y" 
            )
        
        #doğruları tanımlayalım, label etiket, .shift(axes.c2p(a,b)) ile konumlandır
        cline1 = axes.plot(lambda x : x+1)
        cline1label = MathTex("y=x+1").shift(axes.c2p(-5.5,-3))
        cline2 = axes.plot(lambda x : -x+2)
        cline2label=MathTex("y=-x+2").shift(axes.c2p(3,-3))
        
        #value trackerlarla güncelleyerek eğrileri çizelim
        k = ValueTracker(-10)
        mline1 = always_redraw(lambda : axes.plot_implicit_curve(lambda x, y :x-y+1+k.get_value()*(x+y-2),color=BLUE))

        l = ValueTracker(-10)
        mline2 = always_redraw(lambda : axes.plot_implicit_curve(lambda x, y :l.get_value()*(x-y+1)+(x+y-2),color=BLUE))

        #etiketler
        mline1labels = MathTex("(x-y+1)+k(x+y-2)=0",color=PURPLE).to_edge(UL)
        mline2labels = MathTex("k(x-y+1)+(x+y-2)=0",color=PURPLE).to_edge(UL)
        text = Tex("$k=$",color=PURPLE).shift(LEFT*3)
        #DecimalNumber, ondalık sayıyı temsil eden bir mobject, bir ondalık sayı nesnesi oluşturur ve değeri k'nın mevcut değeriyle eşitler
        kvalue = DecimalNumber(k.get_value(),color=PURPLE).next_to(text ,RIGHT)
        kvalue.add_updater(lambda m :m.set_value(k.get_value()))
        kvaluegroup = VGroup(text,kvalue).arrange(buff=0.5).next_to(mline1labels,DOWN)

        lvalue = DecimalNumber(l.get_value(),color=PURPLE).next_to(text ,RIGHT)
        lvalue.add_updater(lambda m :m.set_value(l.get_value()))
        lvaluegroup = VGroup(text,lvalue).arrange(buff=0.5).next_to(mline1labels,DOWN)

        self.play(Create(axes),Create(axes_labels))
        self.play(Create(cline1),Create(cline2),Write(cline1label),Write(cline2label))
        self.wait(5)
        self.add(mline1,mline1labels,kvaluegroup)
        self.wait(5)
        self.play(k.animate.set_value(0),run_time=10)
        self.wait(5)
        self.play(k.animate.set_value(10),run_time=10)
        self.wait(5)
        self.remove(mline1,mline1labels,kvaluegroup)
        self.wait(5)
        self.add(mline2,mline2labels,lvaluegroup)
        self.wait(5)
        self.play(l.animate.set_value(0),run_time=10)
        self.wait(5)
        self.play(l.animate.set_value(10),run_time=10)
        self.wait(5)





