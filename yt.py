from manim import *

class CalculusSlopes (Scene):
    def construct(self):

        plane = NumberPlane( #Creates a cartesian plane with background lines
            x_range=[-4, 4], y_range=[-5, 14], y_length=10, x_length=8,
            axis_config={
                "include_tip": False, #eksendeki okları gösterme
                "include_ticks": False, #eksendeki aralıkları gösterme
            },
            tips=False
        ).add_coordinates()


        graph1 = plane.plot(lambda x: x** 2, x_range=[-3, 3], color=RED)
        graph1_lab = (
            MathTex("f(x)={x}^{2}")
            .next_to(graph1, UR, buff=0.2)
            .set_color(RED)
            .scale(0.8)
        )
        c = ValueTracker(-4) # A mobject that can be used for tracking (real-valued) parameters. Useful for animating parameter changes.
        # ValueTracker, Manim'de belirli bir değeri izlememizi sağlayan bir sınıftır. Bu, özellikle animasyonlar sırasında belirli bir değerin (genellikle bir parametrenin veya değişkenin) zamanla nasıl değiştiğini takip etmek için kullanılır.
        graph2 = always_redraw( # always_redraw ile c her güncellendiğinde grafik otomatik olarak yeniden çizilir (c.get_value())
            lambda: plane.plot(
                lambda x: x ** 2 + c.get_value(), x_range=[-3, 3], color = YELLOW
            )
        )

        graph2_lab = always_redraw(
            lambda: MathTex("f(x) = {x}^{2}+c")
            .next_to(graph2, UR, buff=0.2)
            .set_color(YELLOW)
            .scale(0.8)
        )
        
        k = ValueTracker(-3)
        
        dot1=always_redraw(
            lambda: Dot().move_to(
                plane.coords_to_point(
                    k.get_value(), graph1.underlying_function(k.get_value())
                )
            )
        )

        slope1 = always_redraw(
            lambda: plane.get_secant_slope_group( #bir noktadaki grafiğin eğimini hesaplamak için ikinci bir nokta (x + dx) kullanıyoruz, dx değişim 
                x=k.get_value(), graph=graph1, dx=0.01, secant_line_length=5
            )
        )
        slope2 = always_redraw(
            lambda: plane.get_secant_slope_group(
                x=k.get_value(), graph=graph2, dx=0.01, secant_line_length=5
            )
        )

        dot2 = always_redraw(
            lambda: Dot().move_to(
                plane.coords_to_point(
                    k.get_value(), graph2.underlying_function(k.get_value())
                )
            )
        )
        
        self.play( #LaggedStart animasyon serisinin lag_ratio değerine göre zamanlamasını ayarlıyor
            LaggedStart(DrawBorderThenFill(plane), Create(graph1), Create(graph2)),
            run_time=5, # animasyon süresi
            lag_ratio=1, # animasyonun alt nesnelere uygulanmasından sonraki gecikme
        )
        self.add(slope1, slope2, dot1, dot2, graph1_lab, graph2_lab)
        self.play(
            k.animate.set_value(0), c.animate.set_value(2), run_time=5, rate_func=linear
        )
        self.play(
            k.animate.set_value(3),
            c.animate.set_value(-2),
            run_time=5,
            rate_func=linear,
        )
        self.wait()
