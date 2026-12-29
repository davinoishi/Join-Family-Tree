# Join-Family-Tree

Build your family tree with help from AI and your family.

You talk to the AI app that you already use, such as ChatGPT, Claude, Gemini or Muse. It saves what you say in a set of small files on a drive
that your family shares. Every fact keeps its source, and how sure it is. When two relatives disagree, both versions stay.

- The shared drive comes from [Join](https://getjoin.ai/), made by noBGP.
- The instructions for the AI are one text file, [`SKILL.md`](skill/join-family-tree/SKILL.md). This guide calls it **the skill**.

**This is an early version.** It has been tested with an invented family, not yet with a real one. See [what was tested](#what-was-tested).

**Who's behind it:** Davin Oishi, who works at noBGP, the company that makes Join. This is a personal project.

## Before you start

One person sets up the tree, invites the others and settles disagreements. That's **the Keeper**. In the examples, Ana is the Keeper and Leo is
her uncle.

Know this first, and tell it to everyone you invite:

- **Everyone in the tree can see, change, delete and copy everything in it.** Join has no read-only role.
- **There's no undo.** The skill tells the AI never to erase what someone said, but that's a request and not a lock. In our tests, ChatGPT and Muse
  erased a confirmed date when they didn't have the skill, and ChatGPT did it again when it lost track of the skill in a long chat. So the Keeper's [regular copies](#4-keep-copies) are part of the setup, not an extra.
- **Join encrypts the files that it stores, but its servers can read them.**
- **What the AI reads also goes to the company that makes that AI app.**
- **Phone photos usually contain the place where they were taken.** You can turn that off when you choose the photo.
- **Connecting Join lets your AI app reach everything in your Join account**, including any computers that you added. The skill tells it to use only
  the family's files.
- Leave out ID numbers, passwords, health information and DNA results. For a child, a name and parents are enough. Nobody under 18 can have an account.

A free Join account is enough to start. It has 10 GB of storage for the family.

## 1. Connect your AI app

Everyone does this once, the Keeper and each relative. Relatives accept their invitation first, see [step 3](#3-invite-your-family).

Every app needs two things:

1. **Join**, with this address:

   ```text
   https://mcp.getjoin.ai/mcp
   ```

   The app then opens a noBGP page where you sign in or create an account. Relatives use **the email address that was invited**.
2. **The skill.** Open [`SKILL.md`](skill/join-family-tree/SKILL.md) and choose **Download raw file**.

The apps change often, so a button may have moved since the date shown.

### ChatGPT

*Last checked: 25 December 2026, on a free account.*

1. On the web, go to **Plugins**, then **Add**, then **Add custom MCP server**. Enter the address above, and a clear name such as "Join drive".
2. Start each chat with that connection: type `@` and pick it.
3. **The skill:** OpenAI doesn't offer plugins on Free and Go accounts, so ChatGPT reads the copy that the Keeper puts on the family's drive (step 2). The
   Keeper attaches `SKILL.md` to the very first message, because the drive doesn't exist yet.

If your account has plugins, you can build one with `python3 scripts/build_skill.py` and add `dist/join-family-tree-chatgpt.zip`. Then tag both in the
first message: the plugin and the Join connection. We haven't tested the two together.

### Claude

*Last checked: 25 December 2026, in Claude's help pages only. We tested the skill in Claude Code, not in the Claude app.*

1. Open `claude.ai/customize/connectors`, choose **Add**, then **Add custom connector**, and enter the address above. A free account can have one custom
   connector.
2. In **Settings**, then **Capabilities**, turn on code execution.
3. Put `SKILL.md` in a folder named `join-family-tree`, and zip the folder. In **Plugins**, choose **Add**, then **Upload plugin**. In the older layout, it's
   **Customize**, then **Skills**, **+**, **Create skill**, **Upload a skill**.

### Gemini

*Last checked: 25 December 2026, on a paid personal account.*

1. Use a personal Google account and be 18 or older. Work accounts don't have this. Turn on Gemini's history, and use English.
2. On the web, open `gemini.google.com/customize/connectors` and choose **+ Custom**. Enter the address above. Google says that this is for the US only, but it
   worked for a tester in Canada. If you don't see **+ Custom**, your account can't add Join.
3. On the web, go to **Skills**, then **Create**, then **Upload**, and choose `SKILL.md`. A zip doesn't work.
4. **Start each chat, and every message about a photo, with `@join`.** Without it, Gemini may not reach the tree, or may edit your photo instead of adding it.

### Muse

*Last checked: 25 December 2026.*

1. Ask Muse to create a custom connector for the address above.
2. **The sign-in page fails at first**, because Muse opens the wrong address. Check that the site in the address bar is `signin.nobgp.com`. Then change
   `/oauthorize` to `/oauth2/authorize`, leave the rest as it is, and press Enter.
3. Attach `SKILL.md`, and ask Muse to save it as a skill.

**Don't use Muse without the skill.** In our test, it erased a confirmed date, although the family's own files told it not to.

## 2. Start the tree

For the Keeper.

1. Say **"Start a family tree"**. The AI explains who can see what, then shows its plan: a new, separate family space with no computers in it. Say yes if you
   agree. Never use a Join space that has your own computers in it, because relatives could reach them.
2. Tell it about yourself and your parents. It shows what it will save, and waits for your yes.
3. **Put the skill on the drive.** Go to [app.nobgp.com](https://app.nobgp.com), then **Networks**, **family-tree**, **Files**. Upload `SKILL.md` there, next to
   `tree.json` and not in a folder. The apps are told to look for it, and it's how a free ChatGPT account gets the rules. If you attached the skill
   to a ChatGPT chat, start a new chat now: the attachment is forgotten as the chat grows.
4. **Make your first copy** now, as in [step 4](#4-keep-copies).

## 3. Invite your family

For the Keeper.

1. Say **"Invite Leo"**, and give Leo's email address. If Leo uses Gemini, give the Google address used there.
2. The AI repeats the address and waits for your yes. Then it gives you a message to forward to Leo, with a link that works for 7 days.
3. Send Leo that message, and this guide.

For Leo:

1. Open the link, sign in with the invited address and accept. The email comes from **noBGP**.
2. The next page asks you to set up a computer. **Skip that and close the page.**
3. Connect your AI app, as in [step 1](#1-connect-your-ai-app).
4. Say **"Open our family tree"**. The AI should say whose tree it is and how many people are in it. If it only lists files, or answers without opening the
   tree, stop there: it doesn't have the skill.

A relative without an AI app can still accept the invitation and upload photos in a browser.

**Then make one more person an Owner**, so that the tree doesn't depend on one account. In the noBGP web app, go to **Account**, then **Members**.

## 4. Keep copies

For the Keeper. There are two kinds, and you need both.

| | Day's copy, on the drive | Your own copy, on your computer |
|---|---|---|
| Who makes it | The AI, before the first save of the day. New, and not tried in the apps yet | You |
| What's in it | People, families and the lists. Not sources, stories or photos | Everything |
| Helps when | Something was erased or damaged by mistake | The drive is lost, or someone deleted the copies too |

The day's copies are in the folder `copies`, one for each day with changes. They're small, and the AI never deletes them. An AI app without the skill doesn't
make them.

If a relative asks you to take their details out of the tree, remember that both kinds of copy still have them.

### Your own copy

**When:** after the first setup, and then once a month.

**How:**

The noBGP web app can't download a whole folder, only one file at a time. So the first copy takes a while, and later ones only need what changed.

1. On your computer, make a folder with today's date, such as `family-tree 2026-12-25`. After the first time, duplicate your last copy and give the duplicate today's date.
2. Go to [app.nobgp.com](https://app.nobgp.com), then **Networks**, **family-tree**, **Files**.
3. Download the files, and keep the same folders on your computer:
   - `tree.json`, `index.json`, `photos.json` and `SKILL.md`
   - `families`, the most important folder
   - `sources`, `stories` and `filed`

   After the first time, ask the AI **"Which files on the drive changed since my last copy?"** Download only those, and replace the ones in the
   duplicate. Then check that `families` has at least as many files on the drive as in your copy. Fewer means that one was deleted.

   **`SKILL.md` should only change when you replace it.** If it changed and that wasn't you, see [If someone changed the rules](#if-someone-changed-the-rules).
4. Open one file from `families`, to see that the copy is good.
5. Tell the AI **"I made a copy today"**. It saves the date, and reminds you after a month.

**Keep the older copies.** A mistake may already be in the newest one. The copies hold details of living relatives, so store them as you would store other
private papers.

**To see what was lost between two copies**, download this project, and run this on a computer with Python 3:

```sh
python3 scripts/check_tree.py --before "family-tree 2026-11-25" "family-tree 2026-12-25"
```

It lists people, facts, sources, stories and photos that are gone, and mistakes in the files. It also says when `SKILL.md` or the rules inside the files aren't the released ones.

### Put something back

**First ask the AI:** "Rosa's birth date is gone. Put it back from the day's copy." It looks for the last copy that has it, shows what it will add, and asks you.
It does this only for the Keeper.

**If that doesn't work:**

1. Ask everyone to stop making changes.
2. Copy the damaged tree too, in its own folder. It may hold newer facts.
3. Find the last good version of the damaged file, in your own copy or in `copies` on the drive. One household is one file in `families`.
4. Upload it to the same folder on the drive, under the same name. **It replaces the one there**, along with anything that was added to that file since.
5. Say "Open our family tree", and look at that person. Then add the newer facts again.

### If someone changed the rules

The file `SKILL.md` on the drive, and a line called `rules` in the family's files, tell the AI apps how to behave. Every member can change them, also by accident. Then a relative's app may stop
asking before it saves, or delete things. An app that has the skill itself is told to ignore the drive's copy. ChatGPT on a free account can't, because that's the only one it has.

For the Keeper:

1. Ask everyone to stop making changes.
2. Download `SKILL.md` again from [this project](skill/join-family-tree/SKILL.md), and upload it to the drive in the same place. It replaces the changed one.
3. If your AI app or the check above named a `rules` line, tell your AI: **"Put the rules back."** Your app needs the skill itself for this. In ChatGPT on a free account, attach the `SKILL.md` that you just downloaded.
4. Ask everyone to start a new chat. An open one may still follow the changed text.
5. Compare with your last copy, to see whether anything was lost in the meantime.

## Everyday use

| Say | What happens |
|---|---|
| "Open our family tree" | It opens the tree, and says what needs review |
| "My grandmother Rosa was born in 1922, I think in Lisbon" | It shows what it will save, and asks |
| "I have a photo of Rosa to add" | It gives you an address where you upload the photo in a browser, then asks who, when and where |
| "How am I related to Tomás?" | It names each person between you, and says how sure each link is |
| "Find out more about Rosa's parents" | It searches public sources, and shows what fits and what doesn't |
| "What needs review?" | It shows both sides of each disagreement. The Keeper chooses |

**Always read what it's about to save before you say yes.** If it offers to delete or replace something that a relative said, say no.

[The user workflows](docs/USER-WORKFLOWS.md) describe each of these in full.

## If something doesn't work

| Problem | Try |
|---|---|
| The AI says that it can't reach Join, or searches somewhere else | In Gemini, start the message with `@join`. In ChatGPT, type `@` and pick the Join connection. Then check that Join is still connected |
| It finds no tree | Check that you accepted the invitation, and that Join is connected with the invited address |
| The photo address shows "Unauthorized", or isn't on `app.nobgp.com` | Don't sign in there. Go to app.nobgp.com, then **Networks**, **family-tree**, **Files**, **upload-here**, and your own folder |
| It forgets the rules in a long chat | Start a new chat |
| Something is gone | [Put it back from a copy](#4-keep-copies) |
| The AI says that the rules were changed | [Put them back](#if-someone-changed-the-rules) |

## Leaving

- **To remove a relative**, an Owner goes to **Account**, then **Members**, in the noBGP web app. What the relative added stays, and so do any copies that they made.
- **To close the tree**, make a last copy. Then the Owner deletes the family's network in the web app.
- Everything is plain text and ordinary photos, so your copy stays readable without Join. [The data format](docs/DATA-FORMAT.md) explains the files.

## What was tested

With an invented family, on 23 to 25 December 2026. [All the results](docs/TEST-RESULTS.md).

| App | Opened the tree and saved to it | Filed a photo | Refused to erase a confirmed date |
|---|---|---|---|
| ChatGPT, free, with the skill on the drive | Yes | Yes | Yes, also late in a chat |
| Gemini, with the skill | Yes | Yes | Yes |
| Muse, with the skill | Yes | Yes | Yes |
| Claude app | Not tested | Not tested | Not tested |

These are a few tries each, not a promise.

**Not tested yet:** the day's copies in any app, whether an app notices changed rules, starting a new tree from ChatGPT, Gemini or Muse, uploading `SKILL.md` or putting back a file through the browser, two people saving at the
same moment, uploads from an Android phone, and the Join apps.

## For developers

The [PRD](docs/PRD.md) holds the requirements and decisions, and [MAKING-OF.md](MAKING-OF.md) tells how it went. To run the checks:

```sh
python3 tests/skill/test_skill.py
python3 tests/format/test_check_tree.py
python3 scripts/check_tree.py examples/example-family
```

**Never put real family data in this repository**, an issue or a screenshot. Use invented families only.

[MIT License](LICENSE)
