from manim import *
from typing import Tuple 
#typing modülü Python'da tür belirleme için kullanılan bir modül, Tuple veri türünü kullandık

from config import BACKGROUND_COLOR, TEXT_COLOR, AXES_COLOR
#ana kodu değiştirmeden bu ayarları tek bir yerden yönetmeyi ve güncellemeyi kolaylaştırır

config.background_color = BACKGROUND_COLOR


class ThreeDSpiral(ThreeDScene): # ThreeDScene üst sınıfı, 3D sahneleri oluşturma
    def construct(self):
        axes = ThreeDAxes(
            x_range=(-0.1, 4.25),
            y_range=(-1.5, 1.5),
            z_range=(-1.5, 1.5),
            y_length=5, z_length=5,
            axis_config={"color": AXES_COLOR}
        )

        axes_labels_x = axes.get_x_axis_label(Text("x", color=BLUE)).scale(0.8)
        axes_labels_y = axes.get_y_axis_label(Text("y", color=BLUE)).scale(0.8)
        axes_labels_z = axes.get_z_axis_label(Text("z", color=BLUE)).scale(0.8)

        axes_labels_x.next_to(axes.x_axis.get_end(), DOWN+RIGHT, buff=SMALL_BUFF)
        axes_labels_y.next_to(axes.y_axis.get_end(), RIGHT, buff=SMALL_BUFF)
        axes_labels_z.next_to(axes.z_axis.get_end(), UP+RIGHT, buff=SMALL_BUFF)
        #buff parametresi nesneler arasındaki mesafeyi belirtmek için kullanılır

        self.add(axes_labels_x, axes_labels_y, axes_labels_z)

        #phi yatay, theta dikey düzlemdeki dönüşü belirtir.
        camera_orig_phi, camera_orig_theta = 75*DEGREES, -30*DEGREES
        #kamerayı dikey eksen etrafında eğerek z ekseni etrafında 75 derece döndürülmüş bir bakış 
        #kamerayı aşağı doğru eğerek x-y düzleminin biraz üzerinde bir bakış

        curve, curve_extension, formula = self.show_curve(
            axes=axes, camera_orig_phi=camera_orig_phi, camera_orig_theta=camera_orig_theta)
        self.wait()
        
        self.show_sin(curve=curve, formula=formula,
                      camera_orig_phi=camera_orig_phi, camera_orig_theta=camera_orig_theta)
        self.wait()

        self.show_cos(curve=curve, formula=formula,
                      camera_orig_phi=camera_orig_phi, camera_orig_theta=camera_orig_theta)
        self.wait()

        self.play(FadeOut(axes, curve, curve_extension, formula, axes_labels_x, axes_labels_y, axes_labels_z, shift=IN)) # IN, nesnelerin içeri doğru kaybolmasını sağlar
        self.wait()

    def show_curve(self, axes, camera_orig_phi, camera_orig_theta) -> Tuple[Mobject, Mobject, Mobject]: #eğri, uzantısı ve formülü
        self.add(axes)
        curve, curve_extension = [
            ParametricFunction(
                lambda t: axes.coords_to_point(
                    t, np.exp(complex(0, PI*t)).real, np.exp(complex(0, PI*t)).imag),
                t_range=t_range,
                #karmaşık sayıyı reel kısım ve sanal kısım olarak ayırarak t değişkenine bağlı olarak bir noktanın x ve y koordinatlarını hesaplıyoruz
                color=TEXT_COLOR
            ) for t_range in [(0, 2, 0.1), (2, 4, 0.1)]] #list comprehension
        
        formula = MathTex(
            r"z = e^{i \pi t }, \quad t\in [0, 2]", color=TEXT_COLOR)
        formula.rotate(axis=OUT, angle=90 *
                       DEGREES).rotate(axis=UP, angle=90*DEGREES) 
        formula.next_to(curve, UP + OUT)
        # axis=OUT dışarı axis=UP yukarı yönlü bir dönüş

        self.set_camera_orientation( #başlangıç yönünü
            phi=90*DEGREES, theta=0, focal_distance=10000) #kameranın odaklandığı mesafe
        self.add(axes)
        self.play(Create(curve, run_time=2), Write(formula))
        self.wait()

        self.move_camera(phi=camera_orig_phi, theta=camera_orig_theta)
        self.wait()

        four = MathTex("4", color=TEXT_COLOR).rotate(
            axis=OUT, angle=90*DEGREES).rotate(axis=UP, angle=90*DEGREES)
        four.move_to(formula[0][12])
        self.play(Create(curve_extension, run_time=2),
                  formula[0][12].animate(run_time=1.5).become(four))

        return curve, curve_extension, formula

    def show_sin(self, curve, formula, camera_orig_phi, camera_orig_theta):
        self.move_camera(phi=90*DEGREES, theta=-90 *
                         DEGREES, focal_distance=10000)
        self.remove(formula)
        self.wait()
        sine_text = MathTex(
            r"\sin(\pi t) = \mathfrak{Im}(z)", color=TEXT_COLOR)
        sine_text.rotate(axis=RIGHT, angle=90 *
                         DEGREES).next_to(curve, 6*RIGHT + OUT)
        self.play(Write(sine_text), run_time=1)
        self.wait(4)

        # Overview
        self.add(formula)
        self.move_camera(phi=camera_orig_phi, theta=camera_orig_theta)
        self.play(FadeOut(sine_text, run_time=2))

    def show_cos(self, curve, formula, camera_orig_phi, camera_orig_theta):
        self.move_camera(phi=0, theta=-90*DEGREES, focal_distance=10000)
        self.remove(formula)
        self.wait()
        cosine_text = MathTex(r"\cos( \pi t ) = \mathfrak{Re}(z)",
                              color=TEXT_COLOR).next_to(curve, 6*RIGHT + UP)
        self.play(Write(cosine_text), run_time=1)
        self.wait(4)

        # Overview
        self.add(formula)
        self.move_camera(phi=camera_orig_phi, theta=camera_orig_theta)
        self.play(FadeOut(cosine_text, run_time=2))
