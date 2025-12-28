import numpy as np
from manim import *

class CalculusArea(Scene):
    def construct(self):
        axes = Axes(
            x_range=(-5, 6),
            y_range=(-5, 6),
            axis_config={
                "color": WHITE,
                "include_tip": True, #arrows 
                "include_ticks": False, 
            },
            x_axis_config={"numbers_to_include": [-3, 1, 4]}
        )

        axes_labels = axes.get_axis_labels(
            x_label="x", 
            y_label="y" 
        )


        graph = axes.plot(
            lambda x: 0.1 * (x - 4) * (x - 1) * (x + 3), color=YELLOW
        )
        self.add(axes, axes_labels, graph)

        dx_list = [1, 0.5, 0.3, 0.1, 0.05, 0.025, 0.01] #riemann dikdörtgenlerinin genişlikleri, daha küçük dx değeri daha fazla dikdörtgen, daha kesin riemann toplamı
        rectangles = VGroup( #birden fazla nesneyi bir araya toplamak, tek bir varlık olarak yönetmek için kullanılır
            *[ # bir listeyi alır ve bireysel elemanlara ayırarak VGroup'a ayrı argümanlar olarak geçirir
                axes.get_riemann_rectangles(
                    graph=graph,
                    stroke_width=0.1,
                    stroke_color=WHITE,
                    dx=dx
                )
                for dx in dx_list
            ]
        )
        
        # Riemann sum
        def riemann_sum(function, x_min, x_max, n):
            dx = (x_max - x_min) / n #her alt aralığın genişliği hesaplanır
            x_values = np.linspace(x_min, x_max, n) #x_min'den x_max'e kadar n eşit aralıklı noktalar
            y_values = function(x_values)
            return np.sum(y_values * dx)

        
        text = MathTex("{\displaystyle S=\sum _{i=1}^{n}f(x_{i}^{*})\,\Delta x_{i}}").to_edge(UL)
        text2 = MathTex("\\int_{-5}^{6} f(x)dx = 1.191666666666667").move_to(2*DOWN+3*RIGHT).scale(0.7)
        texts = [MathTex(f"n={10**i}").next_to(text, DOWN*2) for i in range(0, 10)]

        self.play(Write(text))
        self.play(Write(text2))

        self.wait(2)
        first_area = rectangles[0] #en büyük dx değerine karşılık gelen ilk riemann dikdörtgen seti
        count = 0
        riemann_text = None
        for k in range(1, len(dx_list)):
            n = 10**k  # update n value
            integral_result = riemann_sum(
                lambda x: 0.1 * (x - 4) * (x - 1) * (x + 3),
                -5, 6, n
            )
            new_riemann_text = MathTex(f"S_{{{n}}} = {integral_result}").to_edge(UL).scale(0.8)
            if riemann_text is not None:
                self.play(FadeOut(riemann_text))  # bir Mobjenin opaklığını kademeli olarak azaltarak tamamen saydam hale getiren ve sahneden çıkaran bir animasyon
            if count+1 < len(texts):
                self.play(ReplacementTransform(texts[count], texts[count+1])) 
                #bir mobjeyi başka birine dönüştüren bir animasyon
                count = count + 1
                self.wait(0.5)
            new_area = rectangles[k]
            self.play(Transform(first_area, new_area), run_time=3) 
            # orjinali koruyarak hedef objeye dönüştürür 
            if k == 1:
                self.play(FadeOut(text))
            self.play(Write(new_riemann_text))  # Print new Riemann sum
            riemann_text = new_riemann_text
            self.wait(0.5)
