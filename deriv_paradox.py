from manim import * #kütüphaneyi import ettik


class Paradox(Scene):
    def construct(self):

        axes = (
            Axes(
                x_range=[0, 10, 1],
                x_length=9,
                y_range=[0, 20, 5],
                y_length=6,
                axis_config={"include_numbers": True, "include_tip": False}, #eksendeki sayıları görmek için True, eksendeki okları gösterme, False
            )
            .to_edge(DL) #konumlandırma, down left
            .set_color(GREY) #rengi gri olsun
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y") #eksenler

        func = axes.plot(
            lambda x: 0.1 * (x - 2) * (x - 5) * (x - 7) + 7, x_range=[0, 10], color=BLUE
        ) #fonksiyon tanımlama

        #trackers and updater
        x = ValueTracker(7) # x değeri bana hangi x değerime ulaşacağımı gösterecek, takip etmesini istediğim x değerini elde ettim
        dx = ValueTracker(2) # unit length of 2
        #sekant çizgisini oluşturmak için ikisi arasındaki fark olan dx'i alacağım, dx approaches zero -> tangent

        secant = always_redraw( #Redraw the mobject constructed by a function every frame.
            lambda: axes.get_secant_slope_group( #Creates two lines representing dx and df, the labels for dx and df, and the secant to the curve at a particular x-value.
                x=x.get_value(),
                graph=func,
                dx=dx.get_value(),
                dx_line_color=YELLOW,
                dy_line_color=ORANGE,
                dx_label="dx",
                dy_label="dy",
                secant_line_color=GREEN,
                secant_line_length=8,
            )
        )
        #noktaları tanımladım
        dot1 = always_redraw(
            lambda: Dot()
            .scale(0.7)
            .move_to(axes.c2p(x.get_value(), func.underlying_function(x.get_value())))
        )  #this dot is positioned by the value tracker, move 2 axis coordinate to point so move it to the screen on the axis and pick this coordinate to stick to which is the value x and then f of x (x,f(x))
        #valuetracker hareket ettikçe, bu nokta da secant da hareket edecek
        dot2 = always_redraw(
            lambda: Dot()
            .scale(0.7) #scale it down to same size
            .move_to(
                axes.c2p( #move to axes coordinates to point
                    (x).get_value() + dx.get_value(),
                    func.underlying_function(x.get_value() + dx.get_value()),  # (x+dx, f(x+dx)), iki value tracker'a da bağlı
                )
            )
        )

        self.add(axes, axes_labels, func)
        self.play(Create(VGroup(dot1, dot2, secant)))
        self.play(dx.animate.set_value(0.001), run_time=8) # 2 -> 0.001 in 8 sec
        self.wait(2)
        self.play(x.animate.set_value(1), run_time=5)
        self.wait()
        self.play(x.animate.set_value(7), run_time=5)
        self.wait()
        self.play(dx.animate.set_value(2), run_time=6)
        self.wait()