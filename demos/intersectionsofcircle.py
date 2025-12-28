from manim import *


class twocircleintersection(Scene):
    def construct(self):
        axes = Axes (x_range=[-7.111111,7.111111],
                      y_range=[-4,4],
                      x_length=14.222222,
                      y_length=8,
            axis_config={"include_ticks":False,
                         "include_tip":True,
                         "color":WHITE,
                         "tip_height":0.3, #eksen ucundaki okların boyutları, yükseklik
                         "tip_width":0.2} #genişlik
            
            )
        #koordinat eksenlerinin etiketleri
        axes_labels = axes.get_axis_labels(
            x_label="x", 
            y_label="y" 
            )
        
        #iki daireyi tanımladım
        ccirc1 = axes.plot_implicit_curve(lambda x,y : x**2+y**2-4)
        ccirc1label = MathTex("x^2+y^2=4").shift(axes.c2p(-3,-2))
        ccirc2 = axes.plot_implicit_curve(lambda x,y : (x-2)**2+(y-1)**2-5)
        ccirc2label=MathTex("(x-2)^2+(y-1)^2=5").shift(axes.c2p(4,-2))
        
        #k ve l ValueTracker kullanarak kullanarak iki farklı değeri izler, ValueTracker parametreleri izlemek için kullanılabilecek bir mobject. Parametre değişikliklerini canlandırmak için kullanışlıdır
        k = ValueTracker(-5)
        mcurve1 = always_redraw(lambda : axes.plot_implicit_curve(lambda x, y :x**2+y**2-4+k.get_value()*((x-2)**2+(y-1)**2-5),color=BLUE))
        # mcurve1 ve mcurve2 iki dairesel eğrinin birleşimini görselleştiren fonksiyonları tanımlar
        l = ValueTracker(-5)

        mcurve2 = always_redraw(lambda : axes.plot_implicit_curve(lambda x, y :l.get_value()*(x**2+y**2-4)+((x-2)**2+(y-1)**2-5),color=BLUE))
        
        mcurve1labels = MathTex("(x^2+y^2-4)+k\{(x-2)^2+(y-1)^2-5\}=0",color=WHITE).to_edge(UL) #etiketleme
        mcurve2labels = MathTex("k(x^2+y^2-4)+\{(x-2)^2+(y-1)^2-5\}=0",color=WHITE).to_edge(UL) #etiketleme

        text = Tex("$k=$",color=WHITE).shift(LEFT*3)
        kvalue = DecimalNumber(k.get_value(),color=WHITE).next_to(text ,RIGHT)
        kvalue.add_updater(lambda m :m.set_value(k.get_value())) #k değiştikçe kvalue değerini de günceller
        kvaluegroup = VGroup(text,kvalue).arrange(buff=0.5).next_to(mcurve1labels,DOWN)
        # add_updater ile değer izleyicilerinin değerlerini güncelleyen işlevler ekledim
        lvalue = DecimalNumber(l.get_value(),color=WHITE).next_to(text ,RIGHT)
        lvalue.add_updater(lambda m :m.set_value(l.get_value()))
        lvaluegroup = VGroup(text,lvalue).arrange(buff=0.5).next_to(mcurve1labels,DOWN)
        #buff öğeler arasındaki boşluk birimi, oluşturulan grup içindeki öğeleri belirli bir düzen içinde yerleştirmek için .arrange(buff=0.5)
        self.play(Create(axes),Create(axes_labels))
        self.play(Create(ccirc1),Create(ccirc2),Write(ccirc1label),Write(ccirc2label))
        self.wait(5)
        self.add(mcurve1,mcurve1labels,kvaluegroup)
        self.wait(5)
        self.play(k.animate.set_value(-1),run_time=10)
        self.wait(5)
        self.play(k.animate.set_value(0),run_time=10)
        self.wait(5)
        self.play(k.animate.set_value(10),run_time=10)
        self.wait(5)
        self.remove(mcurve1,mcurve1labels,kvaluegroup)
        self.wait(5)
        self.add(mcurve2,mcurve2labels,lvaluegroup)
        self.wait(5)
        self.play(l.animate.set_value(-1),run_time=10)
        self.wait(5)
        self.play(l.animate.set_value(0),run_time=10)
        self.wait(5)
        self.play(l.animate.set_value(10),run_time=10)
        self.wait(5)










