from manim import *

class CalculusArea(Scene):
    def construct(self):
        axes = Axes(
            x_range=(-10, 10),
            y_range=(-10, 10),
            axis_config={
                "color": WHITE,
                "include_tip": True,
                "include_ticks": False,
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
        self.add(axes, graph)

        dx_list = [1, 0.5, 0.3, 0.1, 0.05, 0.025, 0.01]
        rectangles = VGroup(
            *[ 
                axes.get_riemann_rectangles(
                    graph=graph,
                    stroke_width=0.1,
                    stroke_color=WHITE,
                    dx=dx
                )
                for dx in dx_list
            ]
        )
        text = MathTex("{\displaystyle S=\sum _{i=1}^{n}f(x_{i}^{*})\,\Delta x_{i}}").to_edge(UR)
        s_values = [MathTex(f"S_{10**i}=").next_to(text, DOWN*2) for i in range(1, 6)]

        self.play(Write(text))
        self.wait(2)
        first_area = rectangles[0]
        count = 0
        for k in range(1, len(dx_list)):
            if count+1 < len(s_values):
                self.play(ReplacementTransform(s_values[count], s_values[count+1]))
                count=count+1
                self.wait(0.5)
            new_area = rectangles[k]
            self.play(Transform(first_area, new_area), run_time=3)
            self.wait(0.5)

