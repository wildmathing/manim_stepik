# Курс Manim: практикум в браузере

Учебное окружение для JupyterLab на Binder. Настраивать Python, LaTeX и Typst на компьютере ученика не нужно.

- Python 3.12, Manim Community 0.22.1 (Cairo).
- LaTeX (TeX Live), кириллица в Tex и MathTex.
- Typst, включая Typst и MathTypst.
- FFmpeg, системные шрифты с кириллицей.

## Ученику: как начать

1. Перейдите по ссылке Binder, которую выдал преподаватель.
2. Дождитесь загрузки JupyterLab. При первом запуске сборка окружения может занять несколько минут или дольше.
3. Откройте `main.ipynb`, если он ещё не открылся автоматически.
4. Выполните первую ячейку с импортом и настройкой, затем ячейки с баннером Manim, проверкой LaTeX и проверкой Typst. Для выполнения ячейки используйте Shift+Enter.
5. В последней ячейке (Introduction) попробуйте изменить код и снова выполните её. Видео появится под ячейкой.

Не запускайте отдельную установку через pip или apt: все зависимости устанавливает Binder заранее.

## Преподавателю: публикация на GitHub

1. Откройте https://github.com/new и создайте публичный (Public) репозиторий, например `manim-course`. Можно не добавлять автоматически README, .gitignore или лицензию.
2. Распакуйте архив. В репозитории нажмите **Add file → Upload files**. Если репозиторий пустой, ссылка **uploading an existing file** ведёт на ту же страницу.
3. Загрузите содержимое архива, не сам ZIP и не внешнюю папку. В корне репозитория должны находиться `requirements.txt`, `apt.txt`, `runtime.txt`, `main.ipynb`, `manim_setup.py`, `test_scene.py`, `README.md`. Файл `.gitignore` желателен.
4. Нажмите **Commit changes**. Используйте ветку main, а если ваша ветка называется иначе — укажите её имя в ссылке Binder.
5. Откройте https://mybinder.org/ . В поле GitHub repository name or URL введите адрес репозитория, в поле Git ref — main, в поле File to open — `main.ipynb`. Нажмите Launch. Можно использовать готовый шаблон ссылки ниже.

Шаблон ссылки для непосредственного открытия блокнота в JupyterLab:

```
https://mybinder.org/v2/gh/USERNAME/manim-course/main?urlpath=lab/tree/main.ipynb
```

Замените USERNAME на логин GitHub и manim-course на имя репозитория. После успешного теста эту ссылку можно передать ученикам. Откройте её и выполните ячейку настройки и все четыре сцены, чтобы проверить окончательную сборку.

## Самостоятельные сцены

В Jupyter сначала выполните ячейку настройки, затем задайте название сцены в первой строке каждой ячейки с анимацией:

```python
%%manim -ql MyScene

class MyScene(Scene):
    def construct(self):
        self.play(Write(Tex("Привет, мир!")))
        self.wait()
```

Для отдельного файла Python добавьте перед определением класса:

```python
from manim import *
from manim_setup import configure

configure()
```

Находясь в корне репозитория, в терминале можно проверить всё одной командой:

```bash
manim -ql test_scene.py LightThemeBanner LatexCheck TypstCheck Introduction
```

Файл `manim_setup.py` задаёт обычную изменяемую преамбулу LaTeX с кодировкой T2A и русским языком Babel; при необходимости туда можно добавить другие пакеты. Typst использует библиотеку Python, отдельный исполняемый файл Typst не требуется.

## Файлы конфигурации

- `requirements.txt` — версия Manim и поддержка Typst.
- `apt.txt` — Cairo, Pango, FFmpeg, TeX Live, кириллические шрифты и другие системные зависимости.
- `runtime.txt` — версия Python.
- `manim_setup.py` — настройка кириллицы для LaTeX в Manim.
- `main.ipynb` — стартовая тетрадь с примерами.
- `test_scene.py` — те же четыре сцены для запуска из терминала.

## Важные особенности

- В Binder рекомендуется рендеринг с `-ql` (480p, обычно 15 FPS). Рендеринг длинных анимаций или высоких разрешений может превысить ограничения ресурсов.
- Сессии Binder временные. Перед выходом сохраните работу: скачайте блокнот через контекстное меню файла в JupyterLab (Download), отдельно скачайте нужное видео.
- TeX Live содержит распространённые математические пакеты и кириллицу, но это не полный texlive-full. Для некоторых специализированных пакетов понадобится изменить apt.txt.
- После изменения зависимостей Binder пересоберёт окружение для новой ревизии репозитория.
- Публичный mybinder.org — бесплатный ресурс с ограничениями, в том числе для использования как инфраструктуры коммерческого продукта. Для массового запуска в платном курсе заранее ознакомьтесь с правилами Binder и при необходимости согласуйте использование или выберите собственный JupyterHub/BinderHub.

## Документация

- Manim: https://docs.manim.community/en/stable/installation/jupyter.html
- Typst в Manim: https://docs.manim.community/en/stable/guides/using_text.html
- Конфигурация Binder: https://repo2docker.readthedocs.io/en/latest/configuration/
- Правила публичного сервиса: https://mybinder.readthedocs.io/en/latest/about/user-guidelines.html
