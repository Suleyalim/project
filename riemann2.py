from manim import *

class RiemannSumWithCounter(Scene):
    def construct(self):
        # Koordinat eksenlerini çizme
        axes = Axes(
            x_range=[-5, 5], x_length=8, y_range=[-10, 10], y_length=7
        ).add_coordinates()
        self.add(axes)
        
        # Grafiği çizme
        graph = axes.plot(
            lambda x: 0.1 * (x - 4) * (x - 1) * (x + 3), x_range=[-5, 5], color=YELLOW
        )
        self.add(graph)
        
        # Dikdörtgenlerin sayısını belirleme
        dx_list = [1, 0.5, 0.3, 0.1, 0.05, 0.025, 0.01]
        
        # Sayaç için ValueTracker oluşturma
        counter_tracker = ValueTracker(0)
        
        # Sayaç değerini göstermek için DecimalNumber oluşturma
        counter_display = DecimalNumber(counter_tracker.get_value(), num_decimal_places=0)
        counter_display.add_updater(lambda m: m.set_value(counter_tracker.get_value()))
        
        # Sayaçyı ekrana ekleme
        self.add(counter_display)
        
        # Dikdörtgenleri çizme ve sayaç değerini güncelleme
        for dx in dx_list:
            rectangles = axes.get_riemann_rectangles(
                graph=graph,
                x_range=[-5, 5],
                stroke_width=0.1,
                stroke_color=WHITE,
                dx=dx
            )
            self.add(rectangles)
            self.play(Transform(graph, rectangles), run_time=3)
            self.wait(0.5)
            
            # Sayaç değerini artırma
            counter_tracker.increment_value(1)
        
        self.wait()
