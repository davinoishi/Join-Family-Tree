# Making of Join Family Tree

The running story of this project: what got decided, what got tested, and what turned out
to be wrong. Appended to after every working session. Newest entry at the bottom.

The point of this file is the wrong turns. README.md says where things landed; this is
the record of how, so a decision doesn't get re-litigated in six months because nobody
remembers why it went the way it did.

**This repository is public.** Only invented families here, and no private links or account details.

---

## Session 1 — 23 December 2026: the PRD and the user workflows

The idea: an open source family tree research skill, with Join (by noBGP) as the shared file store, usable
from Claude, ChatGPT, Gemini and Muse. Wrote `docs/PRD.md` and `docs/USER-WORKFLOWS.md`. No code.

**Wrong turns**

- **WRONG THEORY: the tree would live on the Keeper's computer, which would have to stay on.** Join's home
  page describes reaching your own computers "while your computer is on". noBGP's docs have something
  better: each network has a shared drive that noBGP stores and serves itself, so no computer is involved.
- **WRONG THEORY: relatives attach photos in the chat and the skill files them.** Inline writes to a shared
  drive stop at 1 MiB, at about 480,000 tokens. The tools that move files properly (`fs_import_file`,
  `fs_write` with `transfer: "page"`) refuse a shared drive as the destination. Photos have to go in
  through a browser for now.
- **One file per person** was the first storage design. Gemini asks the user to confirm every write, so a
  person, their links, a log entry and the index would have meant four prompts per fact. Changed to one
  file per household, with the change history inside it.
- **Contributor and Keeper as real permissions.** There's no read-only role: every member can change and
  delete. The Keeper's extra say is only a rule the skill follows, and the docs say that plainly.
- One zip for every app doesn't work. Claude wants the skill's folder inside the zip, and Gemini wants
  `SKILL.md` at the top.

**Decided**

- Each family gets its own organization with no computers in it. Members can use any computer shared with
  their organization, which is the default, so inviting family into an existing one could expose machines.
- A disagreement is kept as a second claim, never an overwrite.
- MIT license (chosen when the repository was created).

**Verified vs. assumed**

- Tested: `https://mcp.getjoin.ai/mcp` answers with 401 and asks for sign-in.
- Read in the vendor's own pages: Join's privacy policy, noBGP's docs, Google's custom apps page, OpenAI's
  skills page.
- Seen only as search excerpts: Claude's skills and connector pages, OpenAI's custom server page, Google's
  skills pages.
- Third-party only: everything about Muse's connectors and skills. Join in Muse is the biggest unknown.
- Assumed: that a relative can join and use the drive without the Join desktop app, that phone uploads work
  in the web app, and every time target. Tests T1 to T6 in the PRD cover these.
- Sources disagree on whether ChatGPT and Gemini offer skills on personal and free plans.

**Open:** four decisions in PRD section 15, then the tests.

**Added later on 23 December: all four decisions made.** Davin accepted each recommendation: every relative
can edit and delete in version 1, with a warning first; Muse may ship as experimental if it fails T3; a
personal project with the noBGP connection stated in the README; browser uploads for photos if T2 passes.
PRD section 15 now records them. Next are the tests, starting with T3 on Muse and T2 on phones.

## Session 2 — 23 December 2026: the test family on a real drive

Created a free test organization on noBGP with a private network and an invented family of 11 people in four
households. Results are in `docs/TEST-RESULTS.md`.

- Verified: setup from the chat, reading, editing, and refusal of an edit based on an old version
  (`precondition_mismatch`) and of a `create_only` write to a taken name (`already_exists`).
- **Wrong in the PRD:** E7 says one fact takes one write. A fact that disagrees took two, because the review
  mark lives in `index.json`. Not resolved yet.
- The test edits left each file's `changes` list empty, so E5 (keep the old value, who and why) is untested.
- **Nearly a mistake:** the plan was for the maintainer to connect Muse with their own noBGP account. That would
  give an untested connection access to every computer on that account. The app tests should use a
  separate account that belongs only to the test family.
- Not tested: two accounts, truly simultaneous edits, any app other than Claude Code.
