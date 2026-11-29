# Task 9 – Konfigurácia

Claude Code nemá jeden konfiguračný súbor. Nastavenia sú rozdelené do `settings.json` a do
samostatných Markdown súborov v priečinku `.claude/`. Všetky moje zmeny z Week 08 sú na úrovni
projektu, takže sú priamo v repe.

| Súbor | Čo obsahuje | Task |
|---|---|---|
| [`.claude/settings.json`](../../../.claude/settings.json) | zapnutý output style (`"outputStyle": "lab-assistant"`) | 1 |
| [`.claude/output-styles/lab-assistant.md`](../../../.claude/output-styles/lab-assistant.md) | úprava system promptu | 1 |
| [`.claude/commands/sync-upstream.md`](../../../.claude/commands/sync-upstream.md) | slash command `/sync-upstream` | 2 |
| [`AGENTS.md`](../../../AGENTS.md), [`CLAUDE.md`](../../../CLAUDE.md) | inštrukcie pre agenta, `CLAUDE.md` iba importuje `@AGENTS.md` | 3 |
| [`.claude/agents/lab-checker.md`](../../../.claude/agents/lab-checker.md) | „profil“: subagent s vlastným promptom, modelom, effortom, nástrojmi a `maxTurns` | 4, 6 |
| [`.claude/skills/lab-report/SKILL.md`](../../../.claude/skills/lab-report/SKILL.md) | skill `lab-report` | 5 |
| [`.mcp.json`](../../../.mcp.json) | registrácia lokálneho MCP servera `lab-tools` | 7 |
| [`.claude/rules/file-origin-header.md`](../../../.claude/rules/file-origin-header.md) | pravidlo pre nové súbory | 8 |

Okrem toho existuje používateľská konfigurácia `~/.claude/settings.json`, ktorá platí pre všetky moje
projekty. Kópiu prikladám ako [user-settings.json](user-settings.json). Je tam predvolený model
(`opus`), effort a zoznam povolených príkazov. Počas Week 08 som ju nemenil. Z kópie som vynechal
povolené príkazy, ktoré patria k iným mojim projektom.

## Citlivé údaje

V týchto súboroch nie je žiadny kľúč ani heslo, takže nebolo čo cenzurovať. Prihlásenie do Claude Code
je v `~/.claude/.credentials.json` a OpenAI kľúč z Week 06 je v `.env`. Ani jeden sa neodovzdáva a
`.env` je v `.gitignore`.
