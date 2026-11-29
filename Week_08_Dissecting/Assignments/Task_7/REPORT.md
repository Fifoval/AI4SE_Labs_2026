# Task 7 – Lokálny MCP server

## Súbory

- [`server.py`](server.py) – MCP server `lab-tools` s jedným nástrojom `task_outputs(week, task)`. Nástroj
  vráti časť OUTPUT zo zadania tasku, teda čo treba odovzdať.
- [`.mcp.json`](../../../.mcp.json) v koreni repa – podľa neho Claude Code server spustí
  (`python Week_08_Dissecting/Assignments/Task_7/server.py`).

## Ako som to spravil

Najprv som chcel použiť oficiálne Python SDK (`mcp`, FastMCP), ale inštalácia z PyPI mi stále padala
na chybe pri sťahovaní. Server som preto napísal bez knižníc. MCP cez stdio je JSON-RPC 2.0, kde
každá správa je jeden riadok JSON-u. Server odpovedá na `initialize`, `tools/list` a `tools/call`,
notifikácie ignoruje a na neznámu metódu vráti chybu `-32601`. Nástroj má popis a JSON schému
vstupov, podľa ktorých model vie, kedy a ako ho zavolať.

Server som najprv otestoval tak, že som mu cez stdin poslal rovnaké správy, ako posiela Claude Code.

## Dôkaz, že funguje

- V Claude Code sa po `/mcp` ukázal `lab-tools` v sekcii Project ako **Connected**
  ([mcp_connected.png](mcp_connected.png)).
- Asistentovi som zadal: *„Pomocou nástroja task_outputs prejdi tasky 1 až 9 vo week 8 a povedz
  mi, pri ktorých sa odovzdáva screenshot.“* Zavolal `lab-tools [task_outputs]` pre jednotlivé
  tasky a z výsledkov odpovedal, že screenshot sa odovzdáva pri Taskoch 1, 2 a 4
  ([mcp_tool_use.png](mcp_tool_use.png)).
