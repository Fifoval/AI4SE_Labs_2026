# Task 5 – Skill

## Čo som urobil

Vytvoril som jednoduchý skill [`lab-report`](../../../.claude/skills/lab-report/SKILL.md), ktorý napíše
krátky `REPORT.md` k úlohe z labov. Postup je takýto: prečítať `Task_N.md` a vypísať si všetky
požadované OUTPUT, pozrieť sa, čo v priečinku úlohy reálne je, a potom napísať report po slovensky,
v prvej osobe, s odkazmi na súbory a screenshoty.

Claude Code hľadá skilly projektu v `.claude/skills/<názov>/SKILL.md` (osobné sú v `~/.claude/skills/`).
`SKILL.md` má YAML hlavičku s `name` a `description` a pod ňou samotné inštrukcie. Ďalšie súbory
(skripty, šablóny) môžu ležať vedľa neho, ale tento skill ich nepotrebuje. Je hneď vedľa skillov
z Week 05 (`architecture-exploration`, `architecture-decision-record`).

## Prečo práve tento

Report píšem skoro ku každej úlohe a vždy podľa tých istých pravidiel. Doteraz som ich musel opakovať
v každom prompte, teraz sú na jednom mieste. Úmyselne je krátky, lebo úloha žiada jednoduchý skill.
Dôležitý je hlavne `description`, podľa ktorého agent spozná, kedy skill použiť.

## Výsledok

Claude Code skill načítal a ponúka ho ako `/lab-report`. Vďaka `description` by ho agent mal použiť
aj sám, keď v prompte požiadam o report k úlohe. Tento report vznikol práve spustením `/lab-report`.
