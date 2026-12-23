# Test results

Results of the tests in [PRD section 11](PRD.md). All data is invented.

| Test | Status | Date |
|---|---|---|
| T1 Two accounts | Passed: invited, accepted, and an edit from the invited side was read by the Keeper. Assumes that Muse was signed in with the invited account, which the drive doesn't show | 23 Dec 2026 |
| T2 Photos | Partly passed: 13 photos and a video arrived complete. Still to do: 20 files, and which phones work | 23 Dec 2026 |
| T3 Four apps | Claude Code: read and edit work. Muse: editing works, but sign-in needs the link corrected by hand, see below. Next-day check open. ChatGPT: editing works, next-day check open. Gemini: editing works on a paid personal account when the prompt includes `@join`, not available on a work account, next-day check open. The Claude app: not started | 23 Dec 2026 |
| T4 Collision | Partly passed, with one account | 23 Dec 2026 |
| T5 Skill install | Not started | |
| T6 Size | Not started. The test tree has 11 people | |
| T7 Join apps | Not started. Join's public pages don't mention shared drives | |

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

## 23 December 2026: first invitation, and Muse sign-in

**The invitation worked, with two problems for a relative.** Both were seen by the person who accepted it.

1. The email comes from noBGP, a name the relative doesn't know. It was sent through `mcp.nobgp.com`.
2. After accepting, noBGP asks the person to set up a computer. This project doesn't need one.

Whether either changes when the invitation is sent through `mcp.getjoin.ai` is **not tested**. noBGP's docs say
the two addresses differ only in the name the server gives and where a browser that opens the address lands,
which suggests that they don't.

**Muse signs in only with a corrected link.** Muse accepted the address, read Join's sign-in details and showed a Connect button.
Connect opened a page that says "Page not found. This page doesn't exist."

- **Cause:** Muse built the link with the wrong path. It opened `signin.nobgp.com/oauthorize`. Join publishes
  `signin.nobgp.com/oauth2/authorize`.
- **Checked:** the same request, with Muse's own app ID and callback, gives "Page not found" on the first address.
  On the second, it's accepted and goes on to the sign-in page.
- Everything else in Muse's link looked right, including the scope that keeps a connection alive.
- **It repeats.** A second connector, made after Muse was told the exact addresses, opened the same wrong one. The
  corrected address was accepted for that attempt too.
- Both attempts got a new app ID that noBGP accepts, so Muse registers correctly. Only the sign-in link is wrong.
- **Workaround that works:** in the address bar, change `/oauthorize` to `/oauth2/authorize` and press Enter. The
  person testing signed in this way. It's too awkward to ask of a relative.
- **Not known:** whether the fault is in Muse itself or in how it saved the connector, and whether
  the connection lasts until the next day.

**Muse can edit the tree.** With the test prompt, it added one entry to the `changes` list of a household file at
18:53 UTC. Read back from the Keeper's account:

- The file grew by 66 bytes, exactly the length of the entry. Everything else in it is the same.
- No other file was changed, added or removed.
- Not checked: whether Muse sent the file's `sha256`, and whether its answers in the chat were right.

## 23 December 2026: ChatGPT

**ChatGPT can edit the tree.** At 18:58 UTC it added its entry to the same list, after Muse's. Read back from the
Keeper's account:

- Muse's entry is still there, word for word, and the people and facts are the same.
- No other file was changed, added or removed.
- ChatGPT also spread the list over several lines. The data is the same, but the text isn't. An app that
  edits from an older copy will be refused and has to read the file again, which is what E6 requires.
- **It was a free account**, though OpenAI lists custom servers only for Business, Enterprise and Edu.
- Not recorded: how many approvals it asked for, and whether sign-in had any problems.

## 23 December 2026: Gemini depends on the account

| Account | What was seen |
|---|---|
| Personal Google account, paid AI plan | No Connected Apps in the settings, but **+ Custom** is there at `gemini.google.com/customize/connectors` |
| Work Google account | Customize, then Connectors, but no **+ Custom** |

- **The work account is expected.** Google's help page says work and school accounts aren't supported.
- **The setup guide should give the direct address.** The settings menu that Google's help page describes wasn't
  there on this account.
- **Not known:** whether a free personal account has the option, and whether the country matters. Google lists the
  US, age 18 or over, English and History turned on, and names no paid plan. The tester is in Canada, but doesn't know
  which country Google has for the account.
- **Sign-in used Gemini's own Google account**, not the first invited address, and there was no way to choose. A
  second invitation, to that address, solved it. A relative should be invited at the address that their AI app uses.

**Gemini can edit the tree, but the prompt has to include `@join`.** Without it, the test prompt didn't work,
though it named Join. With it, Gemini added its entry at 20:00 UTC. Read back from the Keeper's account:

- The entries from Muse and ChatGPT are still there, word for word.
- The file grew by 74 bytes, exactly the length of the entry.
- No other file was changed, added or removed.
- Not known: whether `@join` is needed in every message or only the first in a chat, and whether an installed skill
  removes the need for it. T5 should check both.
- The tester says that Gemini's answers in the chat were right.
- The computer step appeared again after accepting the second invitation, so expect it every time.
- Not recorded: how many approvals it asked for.

## 23 December 2026: photos and video

13 photos and one video were uploaded through the noBGP app, straight into `media`. Each file was then copied from
the drive to another computer and opened there.

- **All 14 are complete.** Every photo has its start and end markers and full camera size, from 3840 x 2160 to
  3213 x 5712. The video's structure is whole. It wasn't played.
- 43 MB in all. The largest was the video, 10.6 MB. All arrived within about seven seconds of each other.
- The sizes were not compared with the originals on the phone.
- **12 of the 13 photos and the video still contain the GPS position where they were taken.** All 13 have the date.
  The date helps with a family tree. The place is a privacy problem for living people, and nothing warned about it.
- The files went into `media`, not `inbox`, so the skill has to look for new files in both.
- Not recorded: the device and browser used.

**The Join apps are not tested.** Join's site offers Mac, Windows and Android apps, and says iPhone is coming soon.
It describes seeing files on your own computers and phone, and sending photos to a computer. Neither the site nor
the Google Play page mentions a shared drive, so uploading to the family's drive from them may not be possible today.
