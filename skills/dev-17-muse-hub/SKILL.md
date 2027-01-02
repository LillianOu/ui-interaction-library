---
name: dev-17-muse-hub
description: Use when you want to set up a specialist assistant in Meta's Muse AI, or search a large free catalogue for one skill to add to an agent. Muse Hub routes to the open-source toolkit from Atlas-Agents-Hub.
---
# Dev-17 — Muse Hub

**Category:** Tool Library · Dev & Workflow
**Powered by:** [Atlas-Agents-Hub/muse-hub](https://github.com/Atlas-Agents-Hub/muse-hub) (MIT; collected skills keep their own licences)

> This skill is a guide, not a copy. It explains when to use an external toolkit, how to install it and how to get good results. It contains none of the original's text; install the original to use it.

## What it does

Muse Hub is a community toolkit for Meta's Muse AI. It offers two useful things:

- **15 specialist kits.** Each is a ZIP that sets up one Muse assistant for a role, with main instructions, three subchats and a first task to try.
- **A searchable catalogue** of more than 5,200 skills, plus workflows, task starters and connector guides. Most of the skills are collected and adapted from other public GitHub projects.

Treat it as a place to choose from, not something to install whole.

## When to use

- Use when you work in Muse and want an assistant for one role, such as visual design, planning or study.
- Use when you want to compare several existing skills for one job and take the best one.
- Do not use when this library already has an entry for the job. Those entries point to the original tool, which is usually newer than a collected copy.
- Do not use to search the wider skills directory. Use Dev-01 Find Skills.

## Routing

| Job | Use | Why |
| --- | --- | --- |
| Images, animation, video and 3D | Creative Studio kit | Goes from brief and storyboard to final review |
| Screens, user journeys and accessibility | Product & Interface Designer kit | Closest to UX/UI work |
| Tasks, notes and routines | Personal Companion kit | Small kit for everyday planning |
| Lessons, flashcards and quizzes | Learning Coach kit | Turns study material into practice |
| One skill for one job | The search tool, `tools/discover.py` | Exports just your choice, with its licence and source note |
| Motion and interface polish | Design-22 and Design-23 | Go to the originals, not the collected copies |

The other kits cover software, data, automation, infrastructure, AI models, research, claim checking, testing, security, gardening and coordination.

## Install

**A specialist kit, no Terminal needed**

1. Open the [list of specialists](https://github.com/Atlas-Agents-Hub/muse-hub/blob/main/docs/DOWNLOAD_A_SPECIALIST.md) and download one ZIP.
2. Attach it to a new Muse assistant, separate from the one you already use.
3. Ask Muse to read `START_HERE.md` and show you a setup plan. Approve it only after you have read it.

**One skill from the catalogue**

Requirements: Git and Python 3.12 or later. The full download takes about 375 MB.

```bash
git clone --depth 1 https://github.com/Atlas-Agents-Hub/muse-hub.git
cd muse-hub
python3 -B tools/discover.py search "landing page"
python3 -B tools/discover.py build --skill landing-page --to "$HOME/landing-page-skill.zip"
```

## How to ask

- "Here is the Creative Studio kit. Show me the setup plan and wait for my yes. Keep my existing preferences and memory."
- "Search Muse Hub for skills about product photos. Shortlist three with their original source, licence and what each one does."

## Watch-outs

- **Read a skill before you use it.** An agent follows a skill with whatever access you give it. Some catalogue skills tell it to download and run an installer from the internet, and some cover security attack techniques.
- **Check where a skill came from.** Open its `NOTICE.txt`. Skip any that name `aicodedecode/awesome-muse-skills` as the source, or "Awesome Muse Skills contributors" in the licence: 641 of the 5,167 collected skills do, and many skills in that collection do not say who first wrote them.
- **Do not install everything.** Thousands of overlapping skills make it harder for an agent to pick the right one.
- **Connect accounts one at a time.** Connectors are optional. Give each only the access it needs, and keep client, employer and customer data out.
- **Do not assume it is official.** Muse is made by Meta. The repo does not say that Meta runs or endorses it.
- **Quality varies.** The skills come from many authors, and a few are not in English.

## Credit

Muse Hub by Atlas-Agents-Hub, MIT. Checked on 2027-01-02 at commit `42df6aa0` (v1.6.2). The Creative Studio and Personal Companion ZIPs matched their published checksums. The Creative Studio file check and demo, the build check for all 15 kits, the catalogue search and a one-skill export all ran without errors. An automated scan of the files found no compiled programs, but the skills were not read one by one. Setup inside Muse and the connectors were not tested.

## Copy-ready English prompt

```text
Use Muse Hub to find a skill for <job>. Shortlist up to three. For each, give its original source from NOTICE.txt, its licence, what it does, and any commands, downloads or account access it asks for. Leave out skills sourced from aicodedecode/awesome-muse-skills. Do not install or run anything until I pick one.
```
