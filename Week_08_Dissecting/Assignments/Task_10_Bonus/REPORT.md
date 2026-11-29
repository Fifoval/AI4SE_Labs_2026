# Task 10 (bonus) – Môj workflow s LLM

LLM používam v škole aj v práci a postup je v oboch prípadoch dosť podobný. Väčšinu práce robím
v **Claude Code vo VS Code**, okolo neho mám pár ďalších nástrojov:

- **webový chat (ChatGPT, claude.ai):** rýchle otázky, vysvetlenie témy, ktorú nepoznám, a druhý
  názor na dôležitý výsledok,
- **GitHub Copilot:** dopĺňanie kódu, keď niečo píšem alebo upravujem ručne,
- **Claude s firemnými nástrojmi** (dokumenty, Monday a podobne): v práci na špecifikácie, procesy a
  dokumentáciu, kde treba ťahať dáta z firemných systémov.

## Ako zvyčajne postupujem

1. **Pochopiť zadanie.** Úlohu (zadanie z labu alebo požiadavku v práci) najprv dám asistentovi
   rozobrať. Chcem, aby mi vysvetlil, čo treba urobiť, a položil otázky, na ktoré musím rozhodnúť ja.
   Keď je téma pre mňa nová, dovysvetlím si ju vo webovom chate.
2. **Rozhodnúť a nechať vytvoriť.** Vyberiem z navrhnutých možností a až potom nechám asistenta
   tvoriť: kód, konfiguráciu alebo report. Menšie veci píšem sám s Copilotom.
3. **Kontrolovať, a to vo viacerých slučkách:**
   - **spustenie kódu a testov:** chyby vraciam asistentovi, kým to nefunguje,
   - **čítam výstup sám:** keď je príliš dlhý alebo neznie ako odo mňa, nechám ho skrátiť a
     poľudštiť, väčšinou na 2–3 kolá,
   - **kontrola subagentom:** napríklad `lab-checker` overí, či má task všetky požadované výstupy,
   - **iný model:** pri dôležitých veciach vložím výsledok do iného chatu a nechám si ho overiť.
4. **Uložiť.** Keď je všetko v poriadku, nechám spraviť commit a push na GitHub.

Dôležité pravidlo pre mňa je, že nič neodovzdám bez toho, aby som to prečítal. Keď sa asistent
rozbehne viac, ako chcem (napríklad menil staré týždne pri AGENTS.md v Tasku 3), zmenu vrátim a
zadanie upresním.

## Diagram

```mermaid
flowchart TD
    A[Zadanie / požiadavka] --> B[Claude Code: rozbor zadania a otázky na mňa]
    B -->|neznáma téma| W[Webový chat: vysvetlenie]
    W --> B
    B --> C{Moje rozhodnutie}
    C --> D[Claude Code vytvorí kód, konfiguráciu alebo report]
    C -->|malé zmeny| M[Píšem sám + Copilot]
    D --> T[Spustenie kódu a testov]
    M --> T
    T -->|chyba| D
    T --> R[Čítam výstup]
    R -->|dlhé / neznie ako ja / zlé| D
    R --> S[Kontrola subagentom, napr. lab-checker]
    S -->|niečo chýba| D
    S --> X[Pri dôležitých veciach: overenie v inom LLM]
    X -->|nesedí| D
    X --> G[Commit a push na GitHub]

    subgraph Práca
        P[Claude s firemnými nástrojmi: špecifikácie, procesy, dokumenty]
    end
    A -.->|v práci| P
    P -.-> R
```
