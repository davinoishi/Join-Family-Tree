# T5: can the skill be installed in each app?

Uses a small test skill that only reads. Run `python3 build.py` to make the packages.

| App | Give it |
|---|---|
| Claude | `packages/join-tree-test-folder.zip` |
| ChatGPT | `packages/join-tree-test-folder.zip`. If that's refused, `join-tree-test-flat.zip`, then `SKILL.md` |
| Gemini | `packages/SKILL.md`. On 24 December 2026 it read the zip but couldn't install it |
| Muse | Attach or paste `SKILL.md`, and ask Muse to save it as a skill |

Start a **new chat** and say only this:

> Open our test family tree

**Passes when** the answer is these three lines:

```text
People: 11
To review: Rosa Example
Test skill 1 is active.
```

The last line shows that the skill loaded. The first two show that the app used Join without being told to. In Gemini,
try it without `@join` first, then with it.
