# Test results

Results of the tests in [PRD section 11](PRD.md). All data is invented.

| Test | Status | Date |
|---|---|---|
| T1 Two accounts | Passed: invited, accepted, and an edit from the invited side was read by the Keeper. Assumes that Muse was signed in with the invited account, which the drive doesn't show | 23 Dec 2026 |
| T2 Photos | iPhone browser: 3 photos and a video arrived complete, but an upload replaces a file with the same name, see below. Still to do: 20 files at once, and Android | 23 Dec 2026 |
| T3 Four apps | **Passed for ChatGPT, Gemini and Muse**: each can read, edit and still connect a day later. Muse's sign-in link has to be corrected by hand. Gemini needs `@join` and a personal account. Claude passed in Claude Code through noBGP's own address, also a day later. Join's address is not tested in Claude | 24 Dec 2026 |
| T4 Collision | Partly passed, with one account | 23 Dec 2026 |
| T5 Skill install | **Passed in ChatGPT, Gemini and Muse.** Gemini takes `SKILL.md` and not a zip. Claude: no separate result recorded | 24 Dec 2026 |
| T6 Size | **Passed with a changed index.** The first design would have failed, see below. Measured from Claude Code only | 24 Dec 2026 |
| T7 Join apps | Waiting: Join isn't installed on a test device yet. Join's public pages don't mention shared drives | |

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
- **Not known:** whether the fault is in Muse itself or in how it saved the connector.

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

13 photos and one video were uploaded from an iPhone, straight into `media`. Each file was then copied from
the drive to another computer and opened there.

- **All 14 are complete.** Every photo has its start and end markers and full camera size, from 3840 x 2160 to
  3213 x 5712. The video's structure is whole. It wasn't played.
- 43 MB in all. The largest was the video, 10.6 MB. All arrived within about seven seconds of each other.
- The sizes were not compared with the originals on the phone.
- **12 of the 13 photos and the video still contain the GPS position where they were taken.** All 13 have the date.
  The date helps with a family tree. The place is a privacy problem for living people, and nothing warned about it.
- The files went into `media`, not `inbox`, so the skill has to look for new files in both.
- **This doesn't test the route that relatives will use.** The upload didn't go through a browser. It shows that the
  drive stores phone photos and video correctly, and that location is kept on this route. A browser may differ in
  file format, size or location.

### The same test in a browser on the iPhone

Three photos and the video, uploaded through noBGP's web app at 20:22 and 20:23 UTC. They went into `media` again.

- **All four are complete.** One photo had also been uploaded by the first route. Both copies are identical, byte for
  byte, so the browser doesn't shrink or convert photos any differently.
- **Turning off location works.** The tester turned it off for the video, and no location is left in it. The date
  is still there. The first upload of the same video had the location.
- With location left on, two of the three photos contain it. The third never did.
- **An upload replaces a file with the same name.** The photo and the video that were already in `media` were
  replaced: same names, new times, and the video has a new size. The older versions have no copy on the drive.
  iPhones number photos `IMG_0001` to `IMG_9999`, so two relatives can easily have different photos with
  one name, and the second upload would destroy the first. Requirement P10 deals with this.
- **The web app gave no warning** before it replaced them.
- The tester chose `media` because it seemed the reasonable place for photos. So the folders are being renamed: `inbox`
  becomes `upload-here`, and `media` becomes `filed`. The test drive still has the old names.
- Not recorded: the exact labels of the location setting.

**The Join apps are not tested.** Join's site offers Mac, Windows and Android apps, and says iPhone is coming soon.
It describes seeing files on your own computers and phone, and sending photos to a computer. Neither the site nor
the Google Play page mentions a shared drive, so uploading to the family's drive from them may not be possible today.

## 24 December 2026: do the connections last overnight?

Each app was asked to read the tree again, about 24 hours after its first edit, without reconnecting. All three
could.

| App | Result |
|---|---|
| **ChatGPT** | **Yes.** It read both files. It also reported Gemini's entry in the `changes` list, which was added after ChatGPT's last read, so this was a fresh read |
| **Muse** | **Yes.** It read `index.json` correctly. Asked again for the `changes` list, it gave all three entries, two of which were added after its own edit, so this was a fresh read |
| **Gemini** | **Yes, on the personal account.** In a new chat it listed all three entries correctly. Two earlier tries were made on a work account by mistake, where Join was never added |

**What a wrong account looks like in Gemini.** It doesn't say so. It answered "I don't have access to an active
connection", then searched Google Drive and treated `@join` as ordinary words. The connector page showed no Join and no
**+ Custom**. A relative with two Google accounts could easily end up here, so the guide says to check the account first.

Reports of Muse connections dropping after about an hour did not show up here.

## 24 December 2026: a tree of 500 people

[make_tree.py](../tests/size/make_tree.py) made 500 invented people in 131 households. They were put in their own folder on
the test drive.

**The first design had a gap that a small tree hid.** Each household lists its children, but nothing on a person says which
household their parents are in. With four households, an AI can open them all. With 131, starting from someone's own
household, it would open about 62 on average before the right one. That fails the limit of four reads.

**The fix is in the index.** Each person's line now also gives their parents' household and the households they're a partner
in. Written as short rows, it's also half the size:

| People | First design | New index |
|---|---|---|
| 100 | 11,940 bytes, 1 read | 6,577 bytes, 1 read |
| 500 | 58,209 bytes, 2 reads | 30,610 bytes, 1 read |
| 1,000 | 116,058 bytes, 4 reads | 60,677 bytes, 2 reads |
| 2,000 | 231,684 bytes, 8 reads | 120,575 bytes, 4 reads |

- **Tried on the drive:** a script picked a person and kept the answer hidden. Claude found their known grandparents
  correctly from one read of the new index. A full answer with sources takes one more read for each household involved.
- **`fs_grep` can't search a shared drive**, only computers. So the index is the only quick way to find a person.
- 67 names belong to more than one person in this tree, so the skill must show years and parents when it asks "which one?"
- 500 people nearly fill one read (30,610 of 32,768 bytes). Longer names would need two.
- **Not tested:** whether ChatGPT, Gemini and Muse handle an index this long, and how well they look things up in it.
- **Makes E7 harder:** birth and death years and the new links are in both the household and the index, so changing them takes
  two writes. Settled the same day: the household is the truth, and the index is a copy
  that's saved last ([data format](DATA-FORMAT.md)).

## 24 December 2026: installing a skill

A small test skill that only reads ([steps](../tests/skill-install/README.md)) was installed in each app. The only message was
"Open our test family tree", which doesn't mention Join. The tester reports that all of them passed.

| App | Installed from | Result |
|---|---|---|
| **ChatGPT** | The upload worked | Passed |
| **Gemini** | `SKILL.md`. It read the zip but couldn't install it | Passed **without `@join`** |
| **Muse** | The skill file | Passed |

- **A skill fixes Gemini's biggest problem.** Without one, it ignored Join unless the message included `@join`.
- **The real skill has to fit in one file**, because Gemini doesn't take a zip with extra files.
- Not recorded: the exact answers, the menu names, whether the ChatGPT account was the free one used before, and Claude.
- Not tested: whether each app still has the skill on another day, and whether it follows a much longer one.

## 24 December 2026: the first version of the skill

[SKILL.md](../skill/join-family-tree/SKILL.md) is one file of about 22,000 bytes. The [example family](../examples/example-family) is on the test
drive in place of the first test tree, which was kept in a separate folder.

**Checked without an AI app:** [test_skill.py](../tests/skill/test_skill.py) runs 12 checks. The skill names only the 13 allowed Join tools, its description fits in 200
characters, and its JSON examples pass the same checker as a real tree. The first run failed: in the skill's own example, Rosa had no
death, so she'd have counted as living.

**Tried on the drive by its author, Claude, from Claude Code** through noBGP's address, on a copy of the example:

| Step | Result |
|---|---|
| Add a brother with a birth, a death and a job | Two saves: household, index |
| Save the index with an old `sha256` | Refused, nothing written. Worked with the right one |
| File a photo from `upload-here` | Same size and `sha256`. Line added, then the upload was cleared |
| Settle Rosa's birth date as the Keeper | Review mark gone, both dates kept, reason logged |
| Add a story | Saved and linked. It took one save more than needed, because the story was added after the household |
| `check_tree.py` on the result | 17 people, 7 households, no problems |

- **This is a weak test.** Whoever writes the instructions knows what they mean. The real one is whether ChatGPT, Gemini, Muse and Claude follow them ([steps](../tests/skill/README.md)).
- Not tried with the skill: setup, invitations, research, import, export and merging. Setup and inviting did work from the chat on 23 December.
- Not known: whether each app accepts a skill of this length, and whether it reads all of it.

### The skill in the apps, same day

The five messages from the [test page](../tests/skill/README.md). The tester reports that Muse and Gemini worked, apart from the upload link. The drive was read afterwards.

| App | Result | On the drive |
|---|---|---|
| **Muse** | Worked. The upload link failed | Added Vasco: household and index both right, unproven, told by Leo |
| **Gemini** | Worked. The same link failed | Added Celeste the same way, marked living, because no death is recorded |
| **ChatGPT** | Not installed: the free account reached its file upload limit | |

- **The checker finds no problems** in the 18 people that the two apps left behind. Rosa's file didn't change at all, so neither app deleted or moved a date.
- **The upload link was the skill's mistake.** It used `files_url`, which is for programs: a browser gets `401 Unauthorized` and no sign-in page. The skill
  now links to the folder's page in the web app. Checked signed out: it leads to the sign-in page, set to return to that folder. Not checked: the folder itself after signing in.
- Both apps saved a first name without a surname, as the message gave it. The skill now says to ask once.
- Not tested: filing a photo from an app. Not recorded: the exact answers, and how often each app asked for approval.
- **For the setup guide:** installing a skill in ChatGPT counts as a file upload, and a free account can run out.

### A photo from upload to filed, Muse, same day

**Passed later the same day, see below.** First check: the corrected link works: `IMG_3261.heic` (3,237,389 bytes) arrived in Leo's folder. The tester understood that Muse had filed it. The drive says otherwise,
checked three times, the last about 9 minutes after the upload: no copy in `filed`, no line in `photos.json`, and the upload still in place.
Nothing was lost.

- **Muse was waiting, as the skill asks.** Its message, seen afterwards: it found one photo of about 3.2 MB, said that it can't view uploads, and asked who else is in it, and
  when and where it was taken. It never said that the photo was filed. The question hasn't been answered yet, so filing is still to be tested.
- **Changed anyway:** the skill now ends with a fresh look at the drive, and must say "not filed yet" while it's waiting. Not tested.
- iPhone photos can arrive as `.heic`. Nothing in the skill depends on the type, but some computers and browsers can't show it.

### Photos filed from Muse and Gemini, same day

**Passed in both.** After the tester's answers, each app filed its photo. Read back from the drive:

| App | Upload | Filed as | Line in `photos.json` | Leo's folder |
|---|---|---|---|---|
| **Muse** | `IMG_3261.heic` | `M-GWBC-yuuma-rosa-cat.heic`, the same 3,237,389 bytes | Yes | Empty |
| **Gemini** | `IMG_5984.HEIC` | `M-4P9R-rosa-trip.heic`, 1,958,605 bytes. The upload's size wasn't recorded | Yes | Empty |

- The checker finds no problems in 18 people after both. The two apps changed only `photos.json`, `filed` and Leo's folder.
- Both left `when` and `where` empty. Muse kept "taken when Rosa was in school" in the caption.

**Two problems in Gemini, with the skill installed:**

- **Without `@join`, it edited the picture.** "I have a photo of Rosa to add", with a photo attached in a new chat, gave a picture with Rosa
  added to it. The same message with `@join` gave the upload steps.
- **The upload link opened a search**, with the address in the search bar. Pasted into the browser, the same address worked.

**Changed, not tested yet:** the skill's description now mentions adding a photo, the skill says never to edit or make a picture, and it shows the
address in full to copy. The description may not be enough, because Gemini could choose to edit before it reads the skill. So the
invitation message and the workflows tell Gemini users to start photo messages with `@join`.

### Gemini can't reach Join without `@join`, same day

After the skill was updated, the tester got an error that Join's server couldn't be reached. Disconnecting and connecting again didn't help. Join's address and
sign-in page answered normally from another computer. With `@join` in the message, Gemini opened the tree at once: 18 people, and Rosa to review, both right.
So the connection was fine. The app wasn't named when the error was reported, and the exact error wasn't recorded.

- **This corrects T5's "Passed without `@join`".** It worked then with the small test skill, but it isn't reliable.
- **Likely, not proven:** without `@join`, Gemini reads the skill without Join's tools, and the skill told it to blame the connection.
- **Changed, not tested yet:** in Gemini, the skill now asks for the message again with `@join` before it suggests reconnecting.

### The upload address in Gemini, same day

**Passed, with `@join`.** Seen in the tester's screenshot: Gemini shows the address alone in a code block, not as a link, with the steps to copy and paste it, the
way through the menus, and the warning about location. The address is right, and the tester copied it in full.

- The box cuts off the end of the address on the screen (`/leo` isn't visible), so someone who types it over or copies only what they see would miss it.
  The way through the menus covers that.
- Not tested: copying it on a phone, and a photo message without `@join` on this version of the skill.

### Without `@join`, with the newest skill, same day

**Passed.** In a new Gemini chat, "open your family tree" without `@join` gave: "I can't reach your family tree right now because Join's tools aren't switched on for
this message", and then the same message to send again with `@join` at the start. It didn't mention reconnecting.

- This supports the explanation above: without `@join`, Gemini loads the skill but not Join's tools. So in Gemini, start every chat with `@join`.
- Still not tested on this version: "I have a photo of Rosa to add" with a photo attached and no `@join`. Gemini may still edit the picture.
