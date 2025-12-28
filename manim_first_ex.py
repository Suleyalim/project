from manim import * #kütüphaneyi tanımladık

class FirstExample(Scene): #FirstExample adında bir sınıf tanımladık ve bu sınıfın Scene'den miras aldığını ve Scene'in Manim'in sağladığı bir sınıf olduğunu göreceğiz. Scene bizim animasyon tuvalimiz.
    def construct(self):
        purple_circle = Circle(color=PURPLE, fill_opacity=0.8)
        blue_square = Square(color=BLUE, fill_opacity=0.4)
        blue_square.next_to(purple_circle, RIGHT)
        self.add(purple_circle, blue_square)


'''
Mobjects: Manim objects like Circle, Square, ...
Mobjects have properties like color, fill opacity, ...
Some global constants: colors, direction, etc.
'''