# ИИ-агент по докладам «Технологии системной интеграции» (OpenCode + cloud.ru)

## Быстрый старт
1. Установите OpenCode, Python 3.10+ и зависимости: `pip install -r scripts/requirements.txt`
2. Получите API-ключ Foundation Models в консоли cloud.ru и задайте переменную:
   `export CLOUDRU_API_KEY=...` (Windows PowerShell: `$env:CLOUDRU_API_KEY="..."`)
3. Сверьте в `opencode.json` идентификаторы моделей с актуальным списком cloud.ru и при необходимости поправьте.
4. Конвертируйте файлы: `python scripts/convert_docs.py "Темы докладов.docx" topics/topics.md`,
   затем `python scripts/convert_docs.py materials/` (docx/pptx/pdf → md рядом с оригиналами).
5. Отредактируйте `requirements/*.md` под свои требования и баллы.
6. Запуск: `opencode` в корне проекта. Переключение агентов — клавиша Tab.

## Агенты и команды
| Кто | Агент | Команды |
|-----|-------|---------|
| Студент | student-coach | `/check-report <папка>`, `/find-sources <тема>`, `/make-slides <папка>` |
| Преподаватель | teacher-reviewer | `/grade-report <папка>`, `/update-materials <тема>` |
| Подагенты | researcher, presentation-builder | вызываются автоматически или через `@имя` |

## Замечания
- Для поиска в интернете в OpenCode должен быть доступен webfetch (включён) и веб-поиск (встроенный websearch у OpenCode
  требует провайдера OpenCode/Exa либо подключения MCP-сервера поиска). Без поиска агент даст только ссылки, которые вы вставите сами.
- Модель должна поддерживать tool calling (вызов инструментов); при слабых результатах попробуйте другую модель из списка cloud.ru.
- Для разных студентов создавайте отдельные папки `submissions/<фамилия>/`; работы лучше конвертировать в .md.
