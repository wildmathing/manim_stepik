"""Общие настройки Manim для работы в Jupyter и терминале."""

from pathlib import Path
from manim import TexTemplate, config


def configure():
    """Включить русский язык в Tex и MathTex."""

    # Файл сохраняется в конфигурации даже после выполнения %%manim.
    # Это важно для Manim 0.22.1: объект шаблона может быть сброшен.
    template_path = Path(__file__).resolve().with_name("russian.tex")
    config.tex_template_file = str(template_path)
    config.tex_template = TexTemplate.from_file(template_path)
    config.media_width = "100%"
