from manim import *
import numpy as np

class myGraph(Scene):
    CONFIG = {
        "y_max": 5,
        "y_min": -5,
        "x_max": 14,
        "x_min": -2,
        "y_tick_frequency": 1,
        "x_tick_frequency" : 1,
        "axes_color" : WHITE,
        "graph_origin": ORIGIN,
        "x_label_direction": DOWN,
        "y_label_direction":LEFT
    }

def construct(self):
    self.setup_axes(animate=False)
    myGraph = self.get_graph (lambda x: np.log(x)*np.sin(x), color = YELLOW, x_min = 0.5, x_max = 14)
    self.play(Create(myGraph), run_time = 3)

    riemannSettings = {
        "x_min": 2,
        "x_max": 8,
        "fill_opacity": 0.9,
        "stroke_width": 0.05
    }

    iterations = 6
    self.rect_list = self.get_riemann_rectangles_list(myGraph, iterations, start_color = PURPLE, end_color = ORANGE, **riemannSettings)
    flat_rects = self.get_riemann_rectangles(self.get_graph(lambda x: 0), dx=0.25, start_color=invert_color(PURPLE), end_color=invert_color(ORANGE), **riemannSettings)

    rects = self.rect_list[0]
    self.transform_between_riemann_rects(flat_rects, rects, replace_mobject_with_target_in_scene = True, run_time = 3)

    for j in range(4,6):
        for w in self.rect_list[j]:
            color = w.get_color()
            w.set_stroke(color,1.5)
    for j in range(1,6):
        self.transform_between_riemann_rects(
            self.rect_list[j-1], self.rect_list[j], dx=1,replace_mobject_with_target_in_scene = True,run_time=0.9
            )