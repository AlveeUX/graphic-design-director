# Graphic Design Director

A Claude skill that takes graphic design work from brief to final files the way a senior
designer would. You are the creative director. Claude measures, structures, builds and
checks.

Most AI design starts by generating a picture. This skill starts by asking why a reference
works, finds the one strong idea behind it, and builds something original on that idea,
layer by layer, in Figma.

**Contents:** [What it does](#what-it-does) · [Install](#install) · [How to use it](#how-to-use-it) ·
[Updates](#get-updates) · [How it learns](#how-it-learns) ·
[Request contributor access](#request-contributor-access)

## What it does

Use it for social posts, ads, posters, print, packaging, brand identity, web graphics,
presentations and 3D assets.

| Phase | What happens |
| --- | --- |
| 1. Understand | Turns the request into a one-sentence brief and maps the competitors |
| 2. Decode | Breaks each reference into a grid, layers, spacing and exact values, then analyses it |
| 3. Decide | Proposes 2-3 strong ideas with evidence, then **stops for you to choose** |
| 4. Create | Mood board, then background, layout, visual, type, icons and details, one layer at a time |
| 5. Deliver | Every size and format, a short presentation and clean export files |

The analysis covers design basics, Gestalt laws, UX and behavioural laws, and practical
checks such as contrast and licensing.

**What it won't do:** copy a reference, choose the idea for you, or guarantee great taste.
Your judgement still decides how good the result is.

## Install

You need Claude. To let it read and edit Figma files, also connect Figma's MCP server.
Without Figma you still get decode reports, specs and build plans as text.

**Claude Code** (easiest to keep updated)

```
git clone https://github.com/AlveeUX/graphic-design-director.git ~/.claude/skills/graphic-design-director
```

**Claude app**

1. On this page, choose **Code**, then **Download ZIP**, and unzip it.
2. Rename the folder to `graphic-design-director` and zip it again.
3. Upload that zip as a custom skill in Claude's settings.

## How to use it

Share your references and say what you need:

> Here are 3 references from my client, a regional tea brand. We need a set of launch
> posts. Use the graphic design director, standard track.

No references? Ask for directions to choose from:

> My client has no references. Show me clearly different directions for a bakery flyer.

Working in an existing Figma file:

> Here's the Figma file: [link]. Decode the references on page 01. Don't design yet.

Small, exact changes:

> Headline only: tracking to -2%, so it feels tighter. Change nothing else.

**Pick a track** to match the size of the job:

| Track | Best for |
| --- | --- |
| Quick | One post, story or banner for an existing brand |
| Standard | Campaign sets, flyers, landing page graphics, labels |
| Deep | Brand identity, rebrands and major campaigns |

More ready-made prompts are in [`references/prompts.md`](references/prompts.md).

## Get updates

- **Claude Code:** run `git -C ~/.claude/skills/graphic-design-director pull`
- **Claude app:** download the ZIP again and replace the old skill.

## How it learns

The skill has no memory of its own. This repo is its memory.

1. Every run starts by reading the shared [lessons](learnings/LESSONS.md).
2. When an approved contributor finishes a project, Claude writes a short log of what
   worked and what the skill missed, with client details removed.
3. The contributor sends that log as a pull request.
4. When 2 or more runs support the same lesson, the maintainer adds it for everyone.

| | Use the skill | Get updates | Add run logs | Approve lessons |
| --- | --- | --- | --- | --- |
| Anyone | Yes | Yes | No | No |
| Approved contributor | Yes | Yes | Yes | No |
| Maintainer | Yes | Yes | Yes | Yes |

**If you're not a contributor, this skill doesn't log or send anything about your
projects.**

The first 8 lessons are starting rules that haven't been confirmed by logged projects yet.

## Request contributor access

Contributors are designers who use the skill on real projects and share what they learn.

1. Use the skill on at least one project.
2. Open a [contributor request](https://github.com/AlveeUX/graphic-design-director/issues/new?template=contributor-access.yml)
   with a link to your work and what the skill got right or missed.
3. The maintainer reviews it. If you're approved, GitHub sends you an invitation to accept.
4. Follow [`CONTRIBUTING.md`](CONTRIBUTING.md) to add your first run log.

Requests are public, so leave out private contact details and client names.

## What's inside

| Path | Purpose |
| --- | --- |
| `SKILL.md` | The instructions Claude follows |
| `references/` | Workflow, analysis, Figma, print and quality guides |
| `templates/` | Brief, decode report, idea and run log templates |
| `learnings/` | Shared lessons and run logs |
| `scripts/` | Checks for logs and lessons (Python 3.9+, no packages) |
| `MAINTAINING.md` | Access and branch settings for the maintainer |

## Licence

[MIT](LICENSE). You can use, change and share it, including for client work.
