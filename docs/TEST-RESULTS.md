# Test results

Results of the tests in [PRD section 11](PRD.md). All data is invented.

| Test | Status | Date |
|---|---|---|
| T1 Two accounts | Not started | |
| T2 Photos | Not started | |
| T3 Four apps | Claude Code: read and edit work. ChatGPT, Gemini, Muse and the Claude app: not started | 23 Dec 2026 |
| T4 Collision | Partly passed, with one account | 23 Dec 2026 |
| T5 Skill install | Not started | |
| T6 Size | Not started. The test tree has 11 people | |

## 23 December 2026: setup and safe editing

Run from Claude Code through noBGP's connector (`mcp.nobgp.com`, the same tools as Join's address), with
one account.

**Setup worked from the chat.** A new organization, a private network that members can't add computers to,
eight files and three empty folders. All were listed afterwards, and three files were read back and matched. The
network has no computers, so the drive works without one.

**Safe editing worked.**

| Tried | Result |
|---|---|
| Two edits to one household file, both based on the same version | The first was saved. The second was refused with `precondition_mismatch` |
| The refused edit again, on the new version | Saved. Both changes are in the file |
| `create_only` on a file that exists | Refused with `already_exists` |

**What this doesn't show.** Both edits came from one account and may have run one after the other. T4 still
needs two people. The next-day check in T3 is also open.

**Learned**

- A fact that disagrees with an old one takes two writes: the household file, and the review mark in
  `index.json`. E7 promises one write, so either E7 or the place of the review mark has to change.
- The protection works only if the skill sends the file's `sha256` with each edit. The skill must always do
  that.
