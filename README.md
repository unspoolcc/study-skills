# /unspool: free study skills that work with Claude

**Type `/unspool` on any chapter, PDF or set of notes and get reel scripts, quick checks, flashcards, a cram plan and one-page notes.**
Free, no API keys, MIT licence. Made by [Unspool](https://www.unspool.cc/?utm_source=claude-skill), the app that turns one document into reels.
Unspool is not affiliated with Anthropic; "Claude" is Anthropic's trademark.

![Demo: install, type /unspool on a chapter, then /unspool quiz](assets/demo.gif)

## Install in 30 seconds

### Claude Code (terminal, desktop app's Code tab, or web)

1. Paste one line:

   ```
   /plugin install unspool --marketplace unspoolcc/study-skills
   ```

   (Claude Code 2.1.275 or later. On older versions use two lines:
   `/plugin marketplace add unspoolcc/study-skills` then `/plugin install unspool@unspool-study-skills`.)
2. Type `/unspool` and drop in your notes:

   ```
   /unspool chapter-7.pdf
   ```

That's it. If another command you have is already called `/unspool`, type the full name `/unspool:unspool` instead
(plugin skills are always reachable as `/plugin:skill`; the short name works when nothing else uses it).

## What to type

| You type | You get |
|---|---|
| `/unspool <file or text>` | Reel scripts, ~45 s each: hook, short beats, on-screen captions (the default) |
| `/unspool quiz` | One quick-check question per reel, with why the answer is right |
| `/unspool plan <exam date>` | 5 minutes a day until the exam, with spaced reviews (`/unspool plan Jan 8`) |
| `/unspool flashcards` | Key terms as cards, plus a CSV for Anki or Quizlet |
| `/unspool explain` | The hardest page in plain words |
| `/unspool notes` | One page of notes with page numbers |
| `/unspool missed` | Re-teaches only what you got wrong, then re-tests it |
| `/unspool real` | How to turn the scripts into real reels with voice and captions on [unspool.cc](https://www.unspool.cc/?utm_source=claude-skill) |
| `/unspool help` | This menu |

You can also just ask in words ("quiz me on this", "make an Anki deck"): Claude picks the right skill on its own.
Each job is also its own skill, callable directly as `/unspool:reels`, `/unspool:quick-check`, `/unspool:cram-plan`,
`/unspool:flashcards`, `/unspool:explain-simply`, `/unspool:summary`, `/unspool:missed-review` and `/unspool:make-it-real`.

### Claude app (desktop chat) and claude.ai

1. Download [`dist/unspool.zip`](dist/unspool.zip): one upload carries every skill.
2. In Claude, open **Settings → Capabilities** and turn on **Code execution and file creation** (skills need it).
3. Upload the ZIP: **Customize → Skills → + → Upload a skill** (in the newer layout: **Plugins → Add → Upload plugin**).
4. Attach your notes and say *"unspool this"*, or *"unspool plan, my exam is Jan 8"*. In claude.ai chat, skills are
   used when you ask for them in words; typing a `/` command there is not documented.

Skills you add on claude.ai also load in Claude Code when you're signed in with the same account. (Not yet checked: the phone apps.)

**Just one skill, no plugin:** copy its folder into your personal skills folder (`/unspool` needs the others next to it,
so copy them all for that).

```
git clone --depth 1 https://github.com/unspoolcc/study-skills /tmp/study-skills
cp -r /tmp/study-skills/skills/* ~/.claude/skills/
```

They work together: **notes → reels → quiz → missed**, with **plan** deciding what to do each day.

## Troubleshooting

| Problem | Fix |
|---|---|
| `/unspool` does nothing or runs something else | Another command already uses that name: type `/unspool:unspool` (it always works). |
| A skill doesn't start when you ask in words | Name it: "use /unspool quiz on this", or type the command. Check it's installed with `/plugin list`. |
| `/plugin install` says the marketplace can't be added | Update Claude Code (`claude update`), or use the two-line form: `/plugin marketplace add unspoolcc/study-skills`, then `/plugin install unspool@unspool-study-skills`. |
| claude.ai rejects the ZIP | Turn on **Code execution and file creation** (Settings → Capabilities), upload `dist/unspool.zip` as it is (don't unzip and re-zip it). |
| Getting a newer version | `/plugin marketplace update unspool-study-skills`, then `/plugin update unspool`, then restart Claude Code. On claude.ai, upload the new ZIP. |
| Reels feel too long or too short | Ask: "make them about 30 seconds" or "fewer beats". The reels skill aims for about 45 seconds each. |

Still stuck? [Open an issue](../../issues/new/choose).

## What's in this repo

```
study-skills/
├── .claude-plugin/marketplace.json   # makes the repo a Claude Code plugin marketplace
├── skills/unspool/SKILL.md           # the /unspool command: picks the right skill
├── skills/<name>/SKILL.md            # the eight study skills (reels and cram-plan also ship a small Python helper)
├── dist/unspool.zip                  # everything in one ZIP for claude.ai (dist/<name>.zip: single skills)
├── fixtures/                         # made-up sample readings used by the tests
├── tests/                            # trigger and end-to-end tests, and their results (RESULTS.md)
├── scripts/validate.py, build-zips.sh
├── assets/demo.gif
├── .github/                          # CI (validate.yml) and issue templates
├── CHANGELOG.md, CONTRIBUTING.md
└── RESEARCH.md                       # sources behind the format and install steps
```

## Develop

```
python3 scripts/validate.py          # check every SKILL.md against the Agent Skills rules
./scripts/build-zips.sh              # rebuild dist/*.zip
python3 scripts/check_marketplace.py # marketplace paths, versions and ZIPs (CI runs this too)
claude plugin validate .             # Claude Code's own manifest check
python3 tests/run.py all             # run the skill tests with headless Claude Code (plugin installed first)
```

Skills use only the six frontmatter fields that work everywhere (`name`, `description`, `license`, and optionally
`compatibility`, `metadata`, `allowed-tools`), so the same folder works in Claude Code, claude.ai and the API.

## Privacy

The skills run inside your own Claude conversation and send nothing anywhere on their own. Unspool only gets your text
if you choose to: by opening the link and uploading a file on unspool.cc, or, if you've connected Unspool's own connector
in Claude, by saying yes when `/unspool real` asks to start your reels with it.

## Licence

MIT. See [LICENSE](LICENSE). Changes: [CHANGELOG.md](CHANGELOG.md). Contributing: [CONTRIBUTING.md](CONTRIBUTING.md).
