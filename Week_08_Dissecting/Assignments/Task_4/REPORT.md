# Task 4 – Profil

Claude Code nemá profily ani režimy s vlastným system promptom, ktoré by sa prepínali v menu. Má síce
režimy povolení (napr. plan mode), tie však menia iba to, čo agent smie robiť. Najbližšia náhrada
profilu je **vlastný subagent**: súbor v `.claude/agents/`, ktorý má vlastný system prompt, model,
effort a zoznam nástrojov. Hlavný agent ho zavolá, keď sa hodí na úlohu, alebo keď o to požiadam.

Vytvoril som [`.claude/agents/lab-checker.md`](../../../.claude/agents/lab-checker.md)
([profile.png](profile.png)):

- **system prompt:** skontroluje, či priečinok tasku obsahuje všetky výstupy, ktoré žiada `Task_N.md`,
  a odpovie krátkym checklistom,
- **model:** `sonnet`, teda iný a lacnejší ako hlavný agent,
- **effort:** `medium`,
- **nástroje:** iba `Read`, `Grep` a `Glob`, takže nič nezmení.

Teplotu Claude Code nastaviť nedovoľuje. Namiesto nej sa dá meniť iba `effort`, teda ako dôkladne
model nad úlohou premýšľa.
