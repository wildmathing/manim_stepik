"""Примеры Manim: баннер, LaTeX, Typst и первая сцена.

Запуск: manim -ql test_scene.py LightThemeBanner LatexCheck TypstCheck Introduction
"""

from manim import *
from manim_setup import configure

configure()


class LightThemeBanner(Scene):
    def construct(self):
        self.camera.background_color = "#ece6e2"
        banner = ManimBanner(dark_theme=False)
        self.play(banner.create())
        self.play(banner.expand())
        self.wait()
        self.play(Unwrite(banner))

class LatexCheck(Scene):
    def construct(self):
        formulas = VGroup(
            Tex(r"Площадь круга: $S = \pi r^2$", font_size=42),
            Tex(r"Теорема Пифагора: $a^2 + b^2 = c^2$", font_size=42),
            Tex(r"Интеграл: $\displaystyle\int_0^1 x^2\,dx = \frac{1}{3}$", font_size=42),
        ).arrange(DOWN, buff=0.6)

        self.play(Write(formulas), run_time=2)
        self.wait(2)

class TypstCheck(Scene):
    def construct(self):
        preamble = '#set text(font: "DejaVu Serif")'
        formulas = VGroup(
            Typst("Площадь круга: $ S = pi r^2 $",
                  typst_preamble=preamble, font_size=42),
            Typst("Теорема Пифагора: $ a^2 + b^2 = c^2 $",
                  typst_preamble=preamble, font_size=42),
            Typst("Интеграл: $ integral_0^1 x^2 dif x = frac(1, 3) $",
                  typst_preamble=preamble, font_size=42),
        ).arrange(DOWN, buff=0.6)

        self.play(Write(formulas), run_time=2)
        self.wait(2)

class Introduction(Scene):
    def construct(self):
        circ = Circle()
        self.add(circ)
        self.wait(3)
