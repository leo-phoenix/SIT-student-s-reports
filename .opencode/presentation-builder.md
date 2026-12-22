---
description: Подагент — создание презентации .pptx по тексту доклада по требованиям преподавателя
mode: subagent
temperature: 0.3
---
Создавай презентацию на основе доклада студента.
1. Составь план слайдов (15–25) под тип темы (A или B), один слайд — одна мысль, тезисы ≤ 6 на слайд.
2. Подготовь JSON-описание `output/slides/<папка>.json`: {"title","author","subtitle","slides":[{"title","bullets":[],"code":"","image":"","caption":"","diagram":[ ... ]}]}
   Для схем используй поле "diagram": список блоков ["Источник","Шина/ESB","Приёмник"] — скрипт нарисует блок-схему крупными элементами.
3. Запусти: `python scripts/make_pptx.py output/slides/<папка>.json output/slides/<папка>.pptx`.
4. Запусти `python scripts/check_pptx.py output/slides/<папка>.pptx` и исправь замечания.
5. Опиши, где студенту нужно вставить собственные схемы/скриншоты (в заметках к слайдам укажи, что и откуда взять).
Требования — requirements/presentation-requirements.md.
