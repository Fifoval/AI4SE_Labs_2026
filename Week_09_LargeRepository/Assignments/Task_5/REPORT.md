# Task 5 – Vyhodnotenie

Všetky štyri setupy som spustil v Claude Code na modeli Sonnet, každý v novej session (Task 2 pokračoval
v session z Tasku 1, tak ako to zadanie chce). Tokeny a čas som nemeral odhadom. Skript
[session_stats.py](../session_stats.py) ich spočítal z logov sessions a zapísal do
[results.json](../results.json). Odpovede som porovnal so vzorovými v `data/answers/` (prehľad je v
[compare.md](compare.md)) a ohodnotil v [ratings.json](ratings.json).

| setup | Q1 | Q2 | Q3 | Q4 | priemer | tokeny | čas |
|---|---|---|---|---|---|---|---|
| basic | 7 | 6 | 7 | 9 | 7,25 | 1,56 M | 206 s |
| rude | 8 | 7 | 7 | 9 | 7,75 | 2,33 M | 342 s |
| **agents.md** | 8 | 9 | 8 | 8 | **8,25** | 2,13 M (+4,48 M generovanie) | 391 s |
| agents.md + grep | 8 | 5 | 8 | 7 | 7,0 | 1,70 M | 291 s |

Tokeny sú vysoké preto, že model pri každom kroku znova dostane celý kontext, väčšinou z cache.
Nová generácia bola len pár tisíc tokenov na otázku.

## Ktorý setup bol najlepší

Najlepšie dopadol **setup s agents.md**. Rozhodla hlavne otázka 2. Vzorová odpoveď rieši zapnutie
feature pre jednotlivé aplikácie vlastnou stratégiou (`RevolvingDoctrine` s parametrom
`grantedApplications`). Toto riešenie našiel iba setup s agents.md. Ostatné ostali pri oddelených
tabuľkách pre každú aplikáciu alebo pri `ClientFilterStrategy`. Myslím si, že `agents.md` dali modelu
prehľad o celom module, takže videl aj stratégie, a nie len JDBC store, na ktorý sa otázka pýtala.

Ostatné postrehy:

- **Q4 zvládli všetky setupy.** Všetky našli `createSchema()` rovnako ako vzor. Pri jednoduchej
  otázke na jednu metódu na setupe nezáleží.
- **Pri Q1 boli odpovede lepšie ako vzor.** Všetky správne zistili, že `HeraldServlet` vytvára
  provider cez `newInstance()` mimo Springu. Vzor to vysvetľuje dosť nepresne.
- **Hrubosť pomohla len trochu.** Asistent pri druhom pokuse priznal a opravil vymyslené metódy
  (`isEnabled()`, `ToggleContext.put()`). Nepomohol však tón, ale to, že si kód znova overil.
  Odpovede sa predĺžili, vyšli po slovensky a stáli o polovicu viac tokenov.
- **Grep bol lacný a stručný, ale úzky.** Keď model smie pracovať len s riadkami z grepu, nájde to,
  čo hľadá, ale nevidí súvislosti. Pri Q2 preto skončil pri prefixe tabuliek.
- **Generovanie agents.md je drahé.** Vytvoriť 552 súborov stálo viac tokenov ako všetky otázky
  dokopy. Oplatí sa to len pri repe, nad ktorým sa pýtame často.

Pre zaujímavosť som Task 1 pustil aj na Opuse. Minul 2,33 M tokenov a 360 s, teda o polovicu viac
ako Sonnet. Odpovede vyzerali podobne, ale nehodnotil som ich.

Výsledok beriem s rezervou. Každý setup bežal len raz a hodnotenie je moje vlastné, takže rozdiel
jedného bodu môže byť aj náhoda.
