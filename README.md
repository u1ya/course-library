# Course Library

Общая библиотека курсов CUHK-Shenzhen. English mathematical terms и пояснения на русском.

**[Открыть библиотеку онлайн](https://u1ya.github.io/course-library/)**

| Курс | Материалы | Быстрые ссылки |
| --- | --- | --- |
| [MAT2040 · Linear Algebra](courses/MAT2040/) | 14 тем, 24 lecture chapters, assignments, tutorials, sample exams | [Сайт](https://u1ya.github.io/course-library/courses/MAT2040/site/) · [Шпаргалка PDF](courses/MAT2040/notes/MAT2040-Final-Cheat-Sheet.pdf) · [Конспекты](courses/MAT2040/notes/MAT2040-Notes.md) |
| [MAT1001 · Calculus](courses/MAT1001/) | 48 разделов, теоремы, практика, Finals 2022–2025 | [Сайт](https://u1ya.github.io/course-library/courses/MAT1001/site/) · [Конспекты](courses/MAT1001/MAT1001-Notes.md) · [Теоремы](courses/MAT1001/MAT1001-Theorems.md) |
| [PHY1001 · Mechanics](courses/PHY1001/) | 16 глав, 54 блока теории, 48 задач, midterm/final; оригиналы обработаны частично | [Сайт](https://u1ya.github.io/course-library/courses/PHY1001/site/) · [Пособие PDF](courses/PHY1001/notes/PHY1001-Study-Guide.pdf) · [Лист формул](courses/PHY1001/notes/PHY1001-Formula-Sheet.pdf) · [Статус источников](courses/PHY1001/COVERAGE.md) |

## Открыть и поделиться

Онлайн: главная страница библиотеки ведёт к каждому курсу. GitHub показывает PDF и Markdown; HTML-сайты открываются через GitHub Pages.

Без интернета: **Code → Download ZIP**, распаковать, открыть `index.html`. Прогресс и черновики сохраняются локально в браузере. Если браузер ограничивает локальные файлы: `python -m http.server 8000`, затем http://localhost:8000.

## Структура

`courses/<COURSE>/` — отдельная папка курса с README, готовым сайтом, материалами и исходниками. Общая главная страница находится в `index.html`. Для добавления нового курса скопируй эту структуру и добавь карточку на главную и строку в таблицу.

## Сборка и публикация

- `python courses/MAT2040/source/build_site.py`
- `python courses/MAT1001/source/build_site.py`
- `python courses/PHY1001/source/build.py` и `python courses/PHY1001/source/build_pdf.py`
- `python scripts/check_library.py` проверяет ссылки и наличие материалов.
- Для GitHub Pages выбери Settings → Pages → Deploy from a branch → `main`, `/ (root)`. Файл `.nojekyll` уже добавлен.

Библиотека сохраняет предоставленные материалы; отсутствующие исходники не реконструируются. Учебник, задания, slides и экзамены сохраняют права их авторов; общая лицензия на сторонние материалы не назначается. Это студенческий учебный проект, не официальный ресурс университета.
