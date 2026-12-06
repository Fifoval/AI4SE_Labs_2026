# strategy
Built-in toggle strategies (implementations of `ToggleDoctrine` from [core](../core/agents.md)).
- `RevolvingDoctrine` - base class for strategies.
- `WhiteListStrategy`, `BlackListStrategy` - user/group list based.
- `ClientFilterStrategy`, `ServerFilterStrategy` - filter by client / server host.
- `PonderationStrategy` - percentage-based rollout.
- `DarkLaunchStrategy` - dark launch behaviour.
Subfolders: [el](el/agents.md) (expression strategy), [time](time/agents.md) (time strategies).
