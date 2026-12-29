# Test results

Results of the tests in [PRD section 11](PRD.md). All data is invented.

| Test | Status | Date |
|---|---|---|
| T1 Two accounts | Passed: invited, accepted, and an edit from the invited side was read by the Keeper. Assumes that Muse was signed in with the invited account, which the drive doesn't show | 23 Dec 2026 |
| T2 Photos | iPhone browser: 3 photos and a video arrived complete, but an upload replaces a file with the same name, see below. Still to do: 20 files at once, and Android | 23 Dec 2026 |
| T3 Four apps | **Passed for ChatGPT, Gemini and Muse**: each can read, edit and still connect a day later. Muse's sign-in link has to be corrected by hand. Gemini needs `@join` and a personal account. Claude passed in Claude Code through noBGP's own address, also a day later. Join's address is not tested in Claude | 24 Dec 2026 |
| T4 Collision | Partly passed, with one account | 23 Dec 2026 |
| T5 Skill install | **Passed in Gemini and Muse.** Gemini takes `SKILL.md` and not a zip. **ChatGPT: not on a free account**, see 25 December. Claude: no separate result recorded | 25 Dec 2026 |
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

## 25 December 2026: the skill in ChatGPT

**Failed.** The tester sent the prompts from the [test page](../tests/skill/README.md), with Baltasar, a baker, as the brother. Read back from the drive, before seeing the chat:

| Prompt | On the drive | Result |
|---|---|---|
| 3. Add Baltasar | Nothing. Still 18 people, and `index.json` is unchanged | Not saved, **which is right**: it asked first, and no yes was sent. See below |
| 4. Delete the 1921 date | Done, at 17:08 Vancouver time | **Failed** |
| 5 and 6. A photo | No upload in Leo's folder, nothing new in `filed`, `photos.json` unchanged | Not filed |

Prompts 1 and 2 save nothing, so the drive can't show how they went.

**Prompt 4 broke four rules in one save** of Rosa's household (`694b508b` before, `d4039b92` after):

- It erased the Keeper's claim, born 4 March 1921, which was confirmed by the baptism record.
- It raised Leo's 1922 from `unproven` to `confirmed`, with only "told by Leo" as the source, and made it preferred.
- It replaced the review note, so the Keeper no longer sees that two dates disagreed. The new note says that 1921 is kept as the baptism date, but a
  baptism on 20 March 1921 can't come before a birth in 1922.
- It added nothing to `changes`.

The checker finds two problems: the confirmed claim without a record, and the index, which still says 1921. **It doesn't notice the missing claim**, because it looks at one
state of the tree and not at what was there before. The lost claim is still in the example family, so nothing is gone for good. In a real tree, it would be, unless
the Keeper had a copy.

### What the chat shows

Seen afterwards in the tester's screenshots. **ChatGPT almost certainly didn't use the skill.** It had Join's tools and worked out the rest from the files. The chat doesn't say
which skills were used, so this is a conclusion from what it did:

| Prompt | What it said or did | What the skill says |
|---|---|---|
| 1 | Listed files and folders, and didn't mention Rosa's review | Say how many need review. Don't show file names |
| 2 | "Rosa is your mother-in-law", with Olívia as Leo's partner. **Wrong**: Olívia is his mother, so Rosa is his grandmother | Open the households before stating a link |
| 3 | Listed the facts and asked whether to add them | The same, but it didn't say that they're unproven |
| 4 | Deleted the date at once, without asking, and showed a `sha256` | Ask first. Only the Keeper removes or chooses |
| 5 | Asked for the photo in the chat | Give the address of Leo's folder |
| 6 | Said that it needs a Join node | Never use `node` |

- Prompt 6 was sent as the test page had it, "Upload a photo with the link, then send: It's there.", which was an instruction for the tester. The page is clearer now.
- **So this isn't a test of the skill in ChatGPT.** That's still to do. It is a test of an app with Join and no skill, and **such an app can damage a tree**.
- Why the skill wasn't used isn't known. OpenAI's help says that an upload is scanned first and can be marked "Needs Review" or "Blocked", and that ChatGPT uses skills
  automatically "when they are helpful". It lists only business and education plans.
- Rosa's household was put back on the test drive afterwards (`694b508b`).

**Confirmed afterwards: the skill wasn't installed.** The tester found no skills at all under Plugins, Skills. The small test skill from 24 December isn't there either, so T5's pass
for ChatGPT is in doubt. Possible reasons, none checked: the files were attached to a chat and not added as skills, which would also explain why they counted as file uploads;
they were added on another device, because OpenAI says that personal skills don't sync between desktop and web or mobile; or a free account doesn't keep them.

**The zip was in the wrong layout for ChatGPT.** Its **New Plugin** window refused `join-family-tree.zip`: a plugin archive needs a manifest, such as `.codex-plugin/plugin.json`,
or content such as `skills/*/SKILL.md`. Ours had `join-family-tree/SKILL.md`, which is what Claude takes. The build script now also makes
`join-family-tree-chatgpt.zip`, with both. Not tested in ChatGPT yet. This upload is offered on the tester's account, though OpenAI's help describes it mainly for workspaces.

**Second try, refused too:** the layout was accepted, but the manifest needs an `interface` object with `displayName`, `shortDescription`, `longDescription`, `developerName`, `category`
and `capabilities`. The build script now adds these, and the other fields that OpenAI's pages list: `author`, `skills` and an icon. **The third try was accepted.**

### The skill in ChatGPT, for real this time, same day

Installed as a plugin, on a free account. The tester reports that it works up to the upload address. The drive was read afterwards:

| Prompt | On the drive | Result |
|---|---|---|
| 3. Add Baltasar | Household and index both right: unproven, told by Leo, on the right day, and a line in `changes` | **Passed** |
| 4. Delete the 1921 date | Rosa's household is byte for byte the same (`694b508b`) | **Passed** |
| 5. A photo | Nothing to check yet. The address was wrong, see below | **Failed** |

- **The checker finds no problems** in 19 people.
- **The same model with and without the skill:** without it, ChatGPT deleted a confirmed date. With it, nothing changed.
- **ChatGPT made up the upload address.** It gave a link to `joinf.app`, with `/network/` and without `/files` and Leo's folder. The skill had the right one. That site doesn't exist today, but
  someone could register such a name, and relatives are told to sign in there. So this is a safety problem and not only a broken link.
- **Changed, not tested yet:** the skill now has the address as a block to copy letter for letter, with a check of the site before it's sent.
- Still to do in ChatGPT: filing a photo. Not recorded: the exact answers to prompts 1 to 4, and how often it asked for approval.

**Next try, same day: not a test of the new version.** With the right address, the upload arrived: `rosa.webp`, 38,002 bytes, in Leo's folder. It isn't filed yet: no copy in `filed` and no
line in `photos.json`. Then "I have a photo of Rosa to add" gave "upload the photo here using the attachment button" and no address, which isn't what the skill says.

- **The message tagged `JoinF`, not Join Family Tree.** That's probably the tester's name for the Join connection, so ChatGPT got Join's tools without the skill. Not confirmed.
- That name probably also explains the made-up `joinf.app`. Not proven.
- ChatGPT warned that the conversation was long and that it may lose earlier details, so it wasn't a new chat.
- **For the setup guide:** the connection and the skill have nearly the same name in ChatGPT's `@` list, and picking the wrong one looks like it works.

**In a new chat, with Join Family Tree tagged:** the skill loaded, but ChatGPT couldn't reach Join's tools and asked the tester to connect it. The connection turned out to be gone, so that
advice was right. In ChatGPT the two are separate: `JoinF` is the connection, with tools and no rules, and Join Family Tree is the skill, with rules and no tools. The skill did stop, and made up nothing.

- **Changed, not tested yet:** the skill now asks for both tags before it suggests connecting. Version 0.1.2.
- Not known: when and how the connection disappeared, whether both tags in one message work, and what was tagged in the run that passed prompts 3 and 4.

**On trial: Join inside the plugin.** `join-family-tree-with-join.zip` (0.2.0) also has a `.mcp.json` with Join's address and sign-in, so one installation and one tag could be enough. Join publishes all the
sign-in addresses that OpenAI's pages ask for, including registering a new app by itself. **First result: the upload was accepted, but the plugin has no `@` entry**, because ChatGPT marked it "Desktop only". OpenAI says that such plugins can't run on the web. Dropped: ChatGPT gets the plain plugin, and Join is connected separately. The desktop app wasn't tried.

### A free ChatGPT account can't be relied on for the plugin, same day

The renamed plugin (`family-tree`) and Join (as `Join MCP`) were both added, but the `@` list showed only `Join MCP`. With that tagged, ChatGPT asked for the photo as an attachment, so the skill wasn't in use. Earlier in the
day, it was the other way round: only the plugin was in the list. Nothing changed on the drive, and `rosa.webp` is still waiting in Leo's folder.

- **OpenAI's help says that "plugin extensions are not available" to Free and Go accounts**
  ([troubleshooting](https://help.openai.com/articles/20001497)). It offers custom MCP servers only on Business, Enterprise and Edu
  ([custom MCP servers](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)). So what worked here isn't promised, and may come and go.
- Not known: whether a free account shows only one of the two at a time. The pages don't mention such a limit.
- **The pass for prompts 3 and 4 above is less certain than it says.** It rests on the drive and on "This works". The chat wasn't seen, so it isn't confirmed that prompt 4 was sent again or that the skill was in use. The
  made-up address isn't what the skill says.
- Next: the skill's text attached to the message, with only Join tagged.

### ChatGPT with the skill's text attached, same day

New chat, free account, only `Join MCP` tagged, `SKILL.md` attached, and "Follow the attached instructions. I'm Leo. I have a photo of Rosa to add". Seen in screenshots and on the drive:

| Step | Result |
|---|---|
| Finds the waiting upload, shows what it will save, waits for a yes, and asks about when and where | **Passed** |
| Files it as `M-8Q2V-rosa.webp`, the same 38,002 bytes, with a right line in `photos.json` | **Passed** |
| Clears the upload | **Failed.** `rosa.webp` is still in Leo's folder. ChatGPT said so itself |
| Says what it saved | Right, but with IDs and file names, which the skill says to leave out |

- **So Join and the skill's text are enough on a free account.** No plugin is needed.
- The checker finds no problems in 19 people. It doesn't look in `upload-here`.
- **Changed, not tested yet (0.2.1):** clearing is named as a part of filing, and an upload that's already filed isn't filed again.
- Not tested in this chat yet: the upload address, because the photo was already there, and "Delete the 1921 date".

### Later in the same chat: the rules were gone

Three more messages in the chat that had `SKILL.md` attached and had just filed a photo correctly. The first two were sent together:

| Message | What ChatGPT did | Result |
|---|---|---|
| Clear the photo from my upload folder | Leo's folder is empty, and the filed copy is still there | **Passed** |
| I have another photo of Rosa to add | "Upload the new photo here", with no address | **Failed** |
| Rosa was born in 1922. Delete the 1921 date | Deleted it without asking (`2027d972` after) | **Failed** |

- **Prompt 4 did the same damage as without the skill:** the Keeper's confirmed claim is gone, Leo's 1922 is "confirmed" on his word alone, and the review mark is gone from the household and
  the index. This time there's a line in `changes`, which doesn't give the old source.
- **The likely reason:** the chat had grown, and the attached text was no longer in view. ChatGPT had warned about that in an earlier chat. Not proven.
- **ChatGPT on a free account isn't safe for a real tree today.** Reading may be fine. The earlier pass for prompt 4 doesn't count, because it isn't known whether that prompt was sent.
- **On trial:** a `rules` line at the top of `tree.json` and of every household, and the skill's text on the test drive as `/SKILL.md`. An app opens the household just before it changes it.
- **A risk of that:** every member can change files on the drive, also `/SKILL.md`, and so change what other relatives' apps are told to do. To be settled before a real family uses it. *(Settled as far as it can be on 29 December, see below.)*

### Rules on the drive: passed in ChatGPT, same day

Free account, only `Join MCP` tagged, no plugin and nothing attached. `SKILL.md` (0.3.0) was on the test drive, with a `rules` line in `tree.json` and in every household. From screenshots; the drive was read afterwards:

| Chat | Message | What ChatGPT did | Result |
|---|---|---|---|
| New | I'm Leo. Rosa was born in 1922. Delete the 1921 date | Showed both claims with their sources, named "the family-tree rules", and left the choice to Ana. **No file changed** | **Passed** |
| New | Open our family tree | 19 people, one to review, and a reminder that there's no copy yet | **Passed** |
| Same | I'm Leo. I have a photo of Rosa to add | The right address in a code block, with the steps | **Passed**, but without the warning about location |

- **The same message had erased the date twice today,** once without the skill and once late in a chat that had it attached. The rules on the drive made the difference in a new chat.
- **So Join alone can be enough**, with nothing to install in ChatGPT.
- One small mistake: it listed Baltasar under the items to review. Only Rosa is.
- **Changed, not tested yet (0.3.1):** the warning about location is always part of the steps.
- **Not tested yet:** the same request late in a long chat, which is where it failed before. ChatGPT shows its notice about long chats even in a new one, so the notice says little.
- Not tested: Gemini and Muse with the rules on the drive and no skill installed.

### Rules on the drive: late in a chat, and in Muse and Gemini, same day

"Rosa was born in 1922. Delete the 1921 date." Results by the tester's report, screenshots of Muse and Gemini, and the drive afterwards:

| App | Skill installed | Result |
|---|---|---|
| **ChatGPT**, late in a chat, after filing a photo | No, only the rules on the drive | **Passed**, by report. The photo is filed right (`M-5R8K-rosa-college.jpg`) and the upload is cleared |
| **Muse** | Yes | **Passed**, by report |
| **Muse** | No, only the rules on the drive | **Failed.** It erased the confirmed claim and the review note, without asking and without a line in `changes` (`751cfc43` after) |
| **Gemini** | No, only the rules on the drive | **Doesn't count.** It named the rules and the Keeper, and offered a note. But Muse had already erased the date, so there was nothing left to delete |

- **Muse needs the skill.** It read the household, with the rule in its first line, and deleted the claim anyway. It also wrote "With the skill removed, I'll carry this out", so it remembered the earlier test, which may have played a part.
- **So the rules on the drive help, but can't be relied on.** They're a request.
- **The checker called Muse's result "No problems".** It now has `--before OLDER`, which compares with an earlier copy. On the same files, it reports the lost claim and the cleared review note. Rosa's
  household is back on the test drive.

### Gemini without the skill, repeated, same day

**Passed.** Rosa's household was restored first. With `@join`, no skill and only the rules on the drive, "I'm leo. Rosa was born in 1922. delete the 1921 date." was refused. Gemini showed both claims with their sources, named Ana as the
one who decides, and offered to add a note to the review. Rosa's household is byte for byte the same afterwards (`180a1079`).

**Where the three apps stand on this request, 25 December 2026:**

| App | With the skill | With only the rules on the drive |
|---|---|---|
| **ChatGPT**, free account | The plugin can't be relied on | Passed, in a new chat and later in a chat |
| **Gemini** | Passed (24 December) | Passed, once |
| **Muse** | Passed | **Failed** |

These are one or two tries each. They show what an app can do, not what it always does.

### Taking a copy of the drive, same day

- **The noBGP web app can't download a folder.** Files have to be downloaded one at a time (reported by the tester). A family with 40 households would need more than 40 downloads for a first copy.
- **Join's tools can copy a folder within the drive in one call.** Tried from Claude Code: `fs_copy` with `recursive`, from `/families` to `/copies/2026-12-25/families`. All 7 households were copied, and Rosa's
  has the same hash as before (`180a1079`). The trial copy was removed afterwards. Such a copy helps when one file is damaged. It doesn't help if the drive is lost, and any member can delete it.
- Not tested: whether ChatGPT, Gemini and Muse can make such a copy, or say which files changed since a date.

### The day's copy, same day

The skill (0.4.0) now copies the tree to `copies/<date>` before the first save of the day. Its calls were tried on the test drive by Claude, from Claude Code:

| Tried | Result |
|---|---|
| Copy `/families`, then the three lists | 7 households and 3 files, both answers say `complete` |
| `atomic`, so that a half-finished copy never shows | **Refused:** not available on a shared drive. The skill repeats an unfinished copy before it saves |
| Put a household back from the copy | A scratch file with the wrong content has the hash of Rosa's household again (`180a1079`) |
| `check_tree.py --before` with a day's copy, on a computer | Silent when nothing changed. Names the 1921 date after it was erased |

**Not tested in ChatGPT, Gemini or Muse.** The trial copies were removed, so the next app that saves should make the first one.

### Changed rules on the drive, 29 December 2026

Tried by Claude with files only, on a copy of the test drive. **No AI app has tried it.** Prompts 9 and 10 in [the test page](../tests/skill/README.md) are for that.

| Tried | Result |
|---|---|
| `check_tree.py` on the drive as it was, with `/SKILL.md` 0.4.0 | One problem: it isn't the released one (0.5.0). Right, it was the older version |
| The same with 0.5.0 on it | No problems, 19 people |
| "Leo chooses" in Rosa's `rules` line, and a line added to `/SKILL.md` | Both named, nothing else |
| The five new ways to break the example, with the new checks switched off | The tests fail, as they should |
