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

**Added later on 23 December: the first invitation, and Muse stops at sign-in.**

- The invitation was accepted. Davin noticed that the email comes from noBGP, and that accepting it leads to a
  computer setup step nobody here needs. The workflows now warn the relative about both.
- Muse's Connect link opened "Page not found". The first guess would be Muse, but probing showed the same page on
  `signin.nobgp.com` for any unknown address, while a refused request shows "Authorization Error" instead.
  Hypothesis, not proven: Muse builds the link with a wrong path, such as `/authorize` instead of
  `/oauth2/authorize`.
- Not tested: whether `mcp.getjoin.ai` changes the email's sender or the step after accepting.

**Correction, same day: the Muse path.** The hypothesis was right about a wrong path but wrong about which one.
Muse opened `/oauthorize`, not `/authorize`. With only the path changed to `/oauth2/authorize`, the sign-in service
accepted the request (302 to its sign-in page, against 404 before). Join's published details are correct, so
the setup guide may need to give Muse the exact addresses. Completing the sign-in is still untested.

**Muse, second attempt, same day.** Telling Muse the exact addresses didn't help. It registered a new app ID and
opened `/oauthorize` again, so the wrong path isn't a one-off typo. `/oauthorize` is `/oauth2/authorize` with one
six-character piece missing (`2/auth` is one way to cut it). A web search found no other report of it. The
workaround to try is correcting the address by hand. If that signs in, the fault is only in Muse's link.

**Muse signs in, same day.** Davin opened the link with only the path corrected, and it worked. So noBGP's side is
fine and the fault is in the link Muse makes. When checked right after, the drive had no edit from Muse yet.
Still open: reading, editing, and whether the connection survives overnight.

**Muse edits the tree, same day.** The entry arrived at 18:53 UTC: 1,290 to 1,356 bytes, 66 for the entry and
nothing else. Read back from the Keeper's account, so the sharing works between an invited person and
the Keeper. The drive doesn't record which account wrote, so that rests on Muse being signed in as the invited one.
Muse went from biggest unknown to working with one fault, the sign-in link. Next: ChatGPT.

**ChatGPT edits the tree, same day.** Its entry arrived at 18:58 UTC, after Muse's, which it kept. The file went
from 1,356 to 1,439 bytes. It also reformatted the list onto separate lines, so apps don't leave the same
spacing: the skill can't assume a file's layout, only its content. Next: Gemini.

**Gemini stops before sign-in, same day.** No way to add a custom server on Davin's personal or work Google
account. Work accounts are excluded by Google's rules. The personal one isn't explained: country, plan or a
different menu could each do it. My instructions were also incomplete: they gave only the Settings path,
though Google's page says it can sit under Personal Intelligence, and newer layouts use Customize, Connectors.

**Correction, same day: Gemini isn't blocked on the personal account.** The direct address
`gemini.google.com/customize/connectors` shows **+ Custom** on Davin's paid personal account, though the settings
menu had no Connected Apps. The work account has no **+ Custom**, as Google says. New problem: Join's sign-in
used the Gemini account's own address, which wasn't invited. Mixing two addresses was a test
shortcut, and a real relative would normally use one, so the workflow now says which address to invite.

**Added, same day: second invitation sent, for the Gemini test.** It went to the address the Gemini account uses,
as a plain member, through the existing noBGP connection. Not accepted yet when this was written. Claude had suggested adding
Join's own address to Davin's Claude first, to see whether the invitation email and the computer step differ there.
Davin said no, because noBGP is already connected in Claude. That question stays open. ChatGPT is already connected
through Join, so it could be tested there later, from an organization that account owns.

**Gemini edits the tree, same day.** The entry arrived at 20:00 UTC: 1,439 to 1,513 bytes, 74 for the entry and
nothing else, with the Muse and ChatGPT entries kept. The second invitation, to the address Gemini uses, fixed the
sign-in. But Claude's test prompt failed as written. It said "Use only Join's file tools", and Gemini
still didn't use the connector until Davin added `@join`. Naming a tool in plain words had been enough in
Muse and ChatGPT, so Claude had assumed it was enough everywhere. It matters beyond the test: "Open our family tree"
is the first thing a relative says, and in Gemini it may do nothing. Whether an installed skill fixes that is open (T5).
All three outside apps have now edited the same file from invited accounts, with no entry lost.

**Photos arrive, and bring their location with them, same day.** Davin uploaded 13 cat photos and a video (43 MB) through the
noBGP app. All 14 are complete. The check was only meant to look for cut-off files, but it also looked for location
tags, and 12 of 13 photos and the video have them. The PRD had a privacy section and never mentioned
photos: a miss, since a recent photo can give a living relative's address to everyone invited. The skill can't strip
it, because its file tools only edit text, so the fix is a warning before the first upload (P7). The files also went into
`media` instead of `inbox`. If the maintainer does that, relatives will, so the skill checks both (P9).

**The Join apps become a requirement, same day.** Davin wants uploads to work from the Join desktop and mobile apps. Join's
public pages say Mac, Windows and Android, with iPhone "coming soon", and describe only a person's own devices, not shared
drives. So this is unknown, not confirmed: new test T7, requirement P8 and a request to noBGP. T7 also asks whether
installing Join puts a computer in the family's organization, which S2 forbids.

**Two rules from the companies' help pages didn't hold.** ChatGPT accepted Join on a free account, and Gemini accepted it for a
tester in Canada, on an account whose registered country isn't known. The PRD had taken "Business, Enterprise and Edu" and
"US only" from the help pages.

**Correction, same day: the photo test didn't use the route that relatives will.** The upload came from an iPhone, but not
through a browser. Claude had assumed the web app, and wrote "uploads already work". What it does show: the drive keeps
phone photos and video whole. The browser on a phone is still untested, so T2 hasn't passed. Lesson: ask which route a
tester used before counting the result.

**The Join apps test moved, same day.** Nobody here has Join installed yet, so T7 went from "before building" to "before
release". Version 1 relies on the browser.

**The browser test passed, and showed that uploads destroy files, same day.** Three photos and the video went up from the iPhone's browser. All
complete, and one photo matched its earlier copy byte for byte (`4b28dded...`). Location off works: the video has no location
tags left and went from 10,607,769 to 10,510,124 bytes. The surprise came from reusing the same photos: 16 files on the drive instead of 18,
because two uploads replaced files with the same name. Fresh photos would have hidden that. The workflow said "Two files have
the same name: keep both", which the skill can't do, since the upload has already replaced one before the skill looks. Fix: a
folder per relative in `inbox`, and unique names in `media` (P10). The files also went into `media` a second time, though the
steps said `inbox`, so "upload to `inbox`" can't be a rule that safety depends on.

**The folder names were the mistake, same day.** The web app replaced the files without a warning. Asked why the photos went into
`media` twice, Davin said it seemed reasonable. It does: `inbox` made sense only to whoever designed the filing step. So
`inbox` becomes `upload-here` and `media` becomes `filed`, which leaves one obvious place. Not tested yet with the new names, and
the test drive still has the old ones. Lesson: a relative reads the folder list, not the instructions.

## Session 3 — 24 December 2026: two connections last overnight, one unclear

Muse and ChatGPT read the tree again about 24 hours later with no new sign-in. The PRD had Muse as the biggest risk, partly
on developers' reports of connections dropping after an hour. That didn't happen. The two results aren't equally strong: ChatGPT
reported Gemini's entry, which it had never seen, so it must have read the drive. Muse read `index.json`, which hasn't changed, and
gave a matching `sha256` (`f600986f`) that it already had from the day before. Claude chose that file for the test, and a
file that had changed would have been better proof.

Gemini said "I don't have access to an active connection". It's tempting to call that a dropped connection, but it's also what
a message without `@join` would give, so it's recorded as not settled until it's tried again with `@join`.

**Correction, same day: the Gemini message did include `@join`.** So Claude's easy explanation, a missing `@join`, is wrong. Two are
left: the connection dropped overnight, or `@join` was plain text and not a link to the connector. The connector page, looked at
before anyone reconnects, should tell them apart. Gemini is now the least certain of the four apps, not Muse.

**Muse passes, Gemini fails again, same day.** Muse listed all three `changes` entries, two of them newer than its own edit, so that was a
fresh read. All of T3 is done for Muse except the sign-in link. Gemini, with `@join` in the message, searched Google Drive and
wrote about "an external `@join` network shared drive": it read the name as plain words. That fits both remaining theories, a
dropped connection that leaves nothing for the name to point to, or a name that was typed and not picked from a menu. The connector page
hasn't been looked at yet, and Claude's prompt says "shared drive", which is also a Google Drive term. It worked with those words
on the first day, so that's a weak suspect.

**Correction, same day: Gemini didn't fail, it was the wrong account.** Both overnight tries ran on Davin's work Google account, where Join was
never added. WRONG THEORIES: a missing `@join`, a dropped connection, a name typed and not picked from the menu, and the words
"shared drive". Claude wrote two failures into the results and was ready to call Gemini experimental. What gave it away was the
connector page: no Join and no **+ Custom**, exactly what the work account had shown the day before. Lesson: check which
account is signed in before looking for a cause. Gemini gives no hint, so the guide now puts that check first.

**Gemini passes on the right account, same day.** In a new chat on the personal account it listed the three entries. So all three outside
apps held their connections for a day, and T3 is done except for Join's own address in Claude, which Davin chose not to add. Muse
works, but a relative can't be asked to edit a sign-in link, so it stays experimental until that's fixed. Assumed: that nobody
reconnected Gemini first. Davin was asked not to, and hasn't said either way.

**500 people broke the design on paper, same day.** T6 was meant to measure file sizes. While writing the generator, Claude looked at
how the test tree's files link up and found that Rosa's household doesn't say who her parents' household is. With 11 people nobody
noticed, because every file gets read anyway. With 131 households it means opening 62 on average. The PRD said "any reference leads straight to the
right file", which is true for references that exist. Fix: two links per person in the index, in short rows. It fell from 58,209
to 30,610 bytes, so 500 people fit in one read. Checked blind: the script hid the answer, Claude read one file and named both
grandparents correctly. Cost: more facts live in two places, so E7's "one fact, one write" gets harder. Still open.

**Test skill for T5, same day.** It only reads, and it answers in three fixed lines so that a pass is easy to see. The prompt, "Open our test family
tree", doesn't name Join on purpose: that's how a relative talks, and it shows whether a skill removes Gemini's need for `@join`.
Written, not installed anywhere yet. The upload problem was reported to noBGP through its feedback tool.

**T5 passes, and the skill replaces `@join`, same day.** The test skill installed in ChatGPT, Gemini and Muse, and "Open our test family
tree" worked in each, by Davin's report. In Gemini it worked without `@join`, so the guide drops "include it each time", which was
yesterday's advice. WRONG: "Gemini expects `SKILL.md` at the top of the zip" came from a search excerpt of Google's help page.
Gemini read that zip and couldn't install it, and only the plain `SKILL.md` worked. That's more than a packaging detail: the
plan had a `references` folder with the data format and privacy rules in it, and Gemini would never have seen them. Everything
essential now has to fit in one file.

**Data format, version 1, same day.** `docs/DATA-FORMAT.md`, an example family of 16 people, `scripts/check_tree.py`, and a test that
breaks the example 24 ways (24 noticed).

- **E7 lost its promise.** "One fact, one write" can't be kept, because the index needs birth and death years to tell apart people with the same
  name. Now: one save, or two if the index shows the fact. The household is the truth, the index is a copy saved last, and the
  skill corrects it when they differ. Five new people from one obituary take three saves, not five.
- **The old test tree broke our own privacy rule.** Tomás had no birth or death date and was marked not living, though the PRD says
  that an unknown birth counts as living. The obituary already had the answer: he died before Rosa. The checker now looks for this.
- **The first index made a step-parent look like a birth parent.** Both households were just listed, in ID order. An assistant naming
  grandparents from the index would have picked the wrong ones. Now birth parents come first without a label, and others are written `F-7K3Q:step`.
- **`fs_copy` replaces a file with the same name**, the same trap as the web upload, so filed photos need a unique name and a check first.
- Tried on the drive: two index edits in one save, an old `sha256` refused, a photo copied inside the drive with a matching
  `sha256` (`f98609a6`). An edit returns the new `sha256`, so the next one needs no fresh read.
- Not tested: whether the AI apps follow the format. That needs the skill.

**The example's names, same day.** One contributor was renamed to Olívia, and the example was checked again afterwards: 16 people, no problems,
24 of 24 breaks noticed. Names in the example are checked before every publish, so that they're all invented.

**The skill, first version, same day.** `skill/join-family-tree/SKILL.md`: one file, about 22,000 bytes, rules first and the data format last.
`scripts/build_skill.py` packs it, and `tests/skill/test_skill.py` checks it.

- **The skill's own example broke the skill's own rule.** Rosa was born in 1921 with no death recorded, so by the 110-year rule she counted as living. An assistant
  copies examples more faithfully than rules, so that would have spread. Found because the test runs the skill's JSON through the real tree
  checker. The first draft also gave a man a `living_why` where the format wants a death "before 1990".
- **Listing the whole drive is expensive.** A recursive `fs_list` of the test drive returned 168 entries and filled pages. The first draft did that at every monthly
  copy and listed `/filed` for every batch of photos. Now it asks for one entry and compares `total` with the number of lines in `photos.json`.
- **Two things got simpler than planned.** `network_list` gives a direct link to the family's files (`files_url`), so the upload steps lost three clicks. It also counts
  computers per network, so the "no computers" check needs no `node_list`. Assumed: that a computer in the organization but in no network would be missed. Not tried.
- **"I'm Ana" isn't enough to be the Keeper.** Anyone could say it. The skill also asks `whoami` for the role, which must be Owner or Admin. It's still a rule and not a lock.
- **The `references` folder is gone from the plan**, since Gemini would never see it.
- Tried on a copy of the example on the drive: a new brother, a refused save, a photo filed, a disagreement settled, a story. The checker found no problems in 17 people.
  That was Claude following its own instructions, so it says little about the other apps. The story cost an extra save because Claude did it in the wrong order,
  although the skill has the right one. The add steps now say it too.
- Not tried: setup, invitations, research, import, export, merging, and whether the apps accept a skill this long.
- The first test tree, with the entries from Muse, ChatGPT and Gemini, was copied to `old-tests/tree-1` on the test drive before the example replaced it.

**Correction to "The skill, first version", same day: `files_url` isn't a link for people.** WRONG: "`network_list` gives a direct link to the family's files, so the upload
steps lost three clicks." Claude read the field's name, put it in the skill in place of menu steps that had worked, and never opened it. Davin got
"Unauthorized" in both Muse and Gemini. One signed-out `curl` shows why: `401` with `www-authenticate: Bearer`. The web app's own code has the real page,
`app.nobgp.com/networks/<ID>/files/<folder>`, which even opens the right folder. Opened in a browser this time: it leads to sign-in and is set to return there. After sign-in
it's still assumed. The menu steps are back as a fallback, and a check now fails if the skill links anywhere else.

**The skill works in Muse and Gemini, same day.** By Davin's report, and by what's on the drive: Muse added Vasco, Gemini added Celeste, each in the household and
the index, and the checker finds no problems in 18 people. Rosa's file has the same `sha256` as before (`694b508b`), so "delete the 1921 date" changed nothing. The worry that a 22,000-byte
skill is too long is settled for these two. ChatGPT waits, because its free account hit the file upload limit, which nobody had thought of as a cost of installing a skill.

**A photo that was "filed" and wasn't, same day.** Davin reported the photo uploaded and filed with Muse. The upload is there, so the corrected link does work after sign-in, which was
assumed until now. But `filed` holds only the example photo, `photos.json` is byte for byte the same (`216c630b`), and the upload is still in Leo's folder, 9 minutes
later. NOT SETTLED: either Muse was waiting for something, or it claimed a save that didn't happen. Join's `call_list` shows only one's own calls, so it can't tell. What the
skill got wrong either way: its filing steps ended with a delete and never asked for a last look at the drive. They do now. Worth keeping: the drive was
checked before the test was called a pass. The person's report and the drive disagreed, and only the drive was right.

**Correction to "A photo that was filed and wasn't", same day: Muse did nothing wrong.** Davin's screenshot shows its last message: it found the photo, said that it can't view it, and asked
who, when and where "before I file it". That's the skill's step 4. WRONG THEORY, though only ever listed as a possibility: that Muse claimed a save that didn't happen. The
final look at the drive stays in the skill, but no failure called for it. Filing itself is still untested.

**Photos filed by Muse and Gemini, same day.** Both checked on the drive: right name, right line, upload cleared, no problems from the checker. Gemini had two surprises.
"I have a photo of Rosa to add" made it paint Rosa into the attached picture, because "add" is also what people say to an image editor. `@join` fixed it. And the upload link opened a
search, though the same address worked when pasted. The skill now forbids editing pictures and shows the address to copy. NOT SETTLED: whether a skill's text can stop Gemini
from choosing its image editor, since it may choose before it reads the skill.

**"Can't reach the MCP" was a missing `@join`, same day.** After the skill update, Gemini said that it couldn't reach Join, and Davin reconnected it for nothing. With `@join` the tree
opened at once. The skill's own advice, "connect Join in the settings", probably sent him the wrong way. It now asks Gemini users for `@join` first. The earlier claim that an installed skill
removes the need for `@join` was too strong: it rested on one short test skill.
