# Task 3 – AGENTS.md

Claude Code má na to vstavaný slash command `/init`. Prejde repo a vytvorí z neho súbor s
inštrukciami pre agenta, ale volá sa `CLAUDE.md`, nie `AGENTS.md`. `AGENTS.md` vie Claude Code
čítať tiež, no ak v repe je aj `CLAUDE.md`, prednosť má ten. Odporúčaný spôsob, ako mať jeden spoločný
súbor, je dať obsah do `AGENTS.md` a do `CLAUDE.md` iba riadok `@AGENTS.md`, ktorý ho naimportuje.

## Ako som postupoval

1. V novej konverzácii som spustil `/init` ([init.png](init.png)). Vznikol `CLAUDE.md` v koreni repa
   s popisom repa, konvencií a jednotlivých týždňov.
2. Promptom som ho dal premenovať na `AGENTS.md` a vytvoriť `CLAUDE.md`, ktorý ho iba importuje
   ([agents_md.png](agents_md.png)). V prompte som výslovne uviedol, aby nemenil nič v priečinkoch
   `Week_*`. Pri prvom pokuse totiž agent pridal `AGENTS.md` aj do starších týždňov, a to som vrátil.
3. V ďalšom kole som nechal zmeniť nadpis z `# CLAUDE.md` na `# AGENTS.md` a úvod prepísať
   všeobecne pre agentov, nie iba pre Claude Code.

Výsledok je [`AGENTS.md`](../../../AGENTS.md) a [`CLAUDE.md`](../../../CLAUDE.md) v koreni repa.
