"""Общая настройка Manim для занятий в Jupyter и запуска из терминала."""

from manim import TexTemplate, config


def configure():
    """Включить русский язык в Tex и MathTex."""

    config.tex_template = TexTemplate(
        preamble=r"""
\usepackage[T2A]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[english,russian]{babel}
\usepackage{amsmath,amssymb}
"""
    )
    config.media_width = "100%"
