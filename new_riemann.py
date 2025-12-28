from manim import *

class CalculusArea(Scene):
    def construct(self):
        axes = Axes(
            x_range=(-10, 10),
            y_range=(-10, 10),
            axis_config={
                "color": WHITE,
                "include_tip": True, #eksendeki okları göster
                "include_ticks": False, #eksendeki aralıkları gösterme
            },
            tips=False
        )

        axes_labels = axes.get_axis_labels(
            x_label="x", 
            y_label="y" 
        )

        graph = axes.plot(
            lambda x: 0.1 * (x - 4) * (x - 1) * (x + 3), color=YELLOW
        )
        self.add(axes, axes_labels, graph)

        dx_list = [1, 0.5, 0.3, 0.1, 0.05, 0.025, 0.01]
        rectangles = VGroup(
            *[ #ayrıştırma
                axes.get_riemann_rectangles(
                    graph=graph,
                    stroke_width=0.1,
                    stroke_color=WHITE,
                    dx=dx
                )
                for dx in dx_list
            ]
        )
        text = MathTex("{\displaystyle S=\sum _{i=1}^{n}f(x_{i}^{*})\,\Delta x_{i}}").to_edge(UL)
        text2 = MathTex("\int_{-5}^{6} 0.1 \cdot (x - 4) \cdot (x - 1) \cdot (x + 3) \, dx").move_to(2*DOWN+3*RIGHT).scale(0.7)
        texts = [MathTex(f"n={10**i}").next_to(text, DOWN*2) for i in range(0, 10)]

        self.play(Write(text))
        self.play(Write(text2))
        self.wait(2)
        first_area = rectangles[0]
        count = 0
        for k in range(1, len(dx_list)):
            if count+1 < len(texts):
                self.play(ReplacementTransform(texts[count], texts[count+1]))
                count=count+1
                self.wait(0.5)
            new_area = rectangles[k]
            self.play(Transform(first_area, new_area), run_time=3)
            if k == 1:
                self.play(FadeOut(text))
            self.wait(0.5)
       
        

