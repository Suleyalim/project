from manim import *
import numpy as np

class Graphing(Scene):
    def construct(self):
        self.x_min = -3
        self.x_max = 5
        self.y_min = -10
        self.y_max = 10
        self.x_axis_width = 6
        self.y_axis_height = 7
        self.axes_color = WHITE
        self.graph_origin = LEFT*3+DOWN
        self.x_axis_label = "$x$"
        self.y_axis_label = "$y$"
        self.x_labeled_nums = list(range(-3,6,1))
        self.y_labeled_nums = list(range(-10,11,2))

        self.setup_axes(animate=True)

        # The rest of your code...

    def setup_axes(self, animate=False):
        # Define the axes
        x_axis = NumberLine(
            x_range=[self.x_min, self.x_max, self.x_labeled_nums],
            include_numbers=True,
            include_tip=True,
            color=self.axes_color,
            width=self.x_axis_width,
            label_direction=UP,
            label_buff=0.5,
            stroke_width=2,
        )
        y_axis = NumberLine(
            x_range=[self.y_min, self.y_max, self.y_labeled_nums],
            include_numbers=True,
            include_tip=True,
            color=self.axes_color,
            height=self.y_axis_height,
            label_direction=RIGHT,
            label_buff=0.5,
            stroke_width=2,
        )

        # Position the axes
        x_axis.next_to(self.graph_origin, DOWN, buff=0)
        y_axis.next_to(self.graph_origin, LEFT, buff=0)

        # Add labels
        x_label = MathTex(self.x_axis_label).next_to(x_axis, DOWN, buff=0.5)
        y_label = MathTex(self.y_axis_label).next_to(y_axis, LEFT, buff=0.5)

        # Create a group to hold the axes and labels
        axes = VGroup(x_axis, y_axis, x_label, y_label)

        # Animate the creation of the axes if requested
        if animate:
            self.play(Create(axes))
        else:
            self.add(axes)
