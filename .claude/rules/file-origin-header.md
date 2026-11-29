# Rule: mark who created a new file

Whenever you create a **new** file inside `Week_08_Dissecting/`, start it with a one-line comment saying
which agent and model created it, in the comment syntax of that file type:

- Python, shell, YAML: `# Created by Claude Code (model: <model id>)`
- Markdown, HTML: `<!-- Created by Claude Code (model: <model id>) -->`
- JSON (no comments allowed): add a top-level `"_created_by": "Claude Code (model: <model id>)"` field

Use your real model id. Do not add the line to files you only edit, and do not apply this rule outside
`Week_08_Dissecting/`.

Exceptions: `REPORT.md` and `conversation.md` files never get this line.
