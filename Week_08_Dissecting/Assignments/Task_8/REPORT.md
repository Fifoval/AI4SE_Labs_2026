# Task 8 – Pravidlo

## Pravidlo

Claude Code načítava pravidlá zo súborov v `.claude/rules/`, a to na začiatku každej konverzácie
(rovnako ako `CLAUDE.md`). Vytvoril som [`.claude/rules/file-origin-header.md`](../../../.claude/rules/file-origin-header.md):
každý **nový** súbor v `Week_08_Dissecting/` musí začínať riadkom, ktorý hovorí, aký agent a model ho
vytvoril. Pravidlo je obmedzené na Week 08, aby nezasahovalo do starších týždňov.

## Overenie

V novej konverzácii som zadal obyčajnú úlohu bez zmienky o pravidle: *„Vytvor v
Week_08_Dissecting/Assignments/Task_8/ malý Python skript count_tasks.py, ktorý vypíše, koľko taskov
má Week 8.“*

Asistent vytvoril [`count_tasks.py`](count_tasks.py) a jeho prvý riadok je
`# Created by Claude Code (model: claude-opus-5-5)`. V odpovedi sám uviedol, že hlavičku pridal podľa
pravidla `file-origin-header.md`. Celá konverzácia je v [conversation.md](conversation.md), screenshot
v [rule_respected.png](rule_respected.png).
