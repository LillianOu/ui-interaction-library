---
name: video-10-openmontage
description: Use when you want an AI coding agent to run a whole video production, from research and script to voice, footage, captions and final render, or to turn a long video into clips, dub it, or build a montage from free stock footage. Routes to calesthio's OpenMontage.
---
# Video-10 — OpenMontage

**Category:** Tool Library · Video & Media
**Powered by:** [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage) (AGPL-3.0)
**Website:** https://openmontage.video

> This entry is a guide, not a copy. It explains when to use an external tool, how to install it and how to get good results. It contains none of the original's text or code; install the original to use it.

## What it does

OpenMontage is a full project you open in your AI coding tool, not a single skill. You describe the video in plain language, and the agent works through research, proposal, script, scene plan, assets, edit and final render. It stops for your approval at the creative steps. A local storyboard page, called Backlot, shows each scene, its versions and what it cost.

It can work with free tools only (offline voice, open archive footage, code-based animation), or use paid image, video, voice and music services when you add your own keys.

## When to use

- Use for explainers and documentary-style videos that need research, narration, music and captions together.
- Use to make an original video with the pacing or structure of a reference video you like.
- Use to cut a long video or podcast into short clips, or to subtitle and dub a finished video.
- Use for a montage of real footage from free stock libraries and open archives.
- Do not use for a short animated card, reel or title sequence. Use Video-01 HyperFrames Video.
- Do not use when you want to finish the edit by hand or send it to Premiere or DaVinci. Use Video-03 OpenFilm.
- Do not use for one product promo of a website or app. Use Video-04 Remotion Shotcraft.
- Do not use when you only need a prompt for an AI video generator. Use Video-09 AI Video Prompt Director.

## Routing

You don't call these by command. Name the type of video and the agent picks the matching pipeline.

| Job | Ask for | Good for |
| --- | --- | --- |
| Teach a topic | Animated explainer | Tutorials and educational content |
| Motion graphics or moving type | Animation | Social posts and abstract ideas |
| Cartoon character acting | Character animation | Simple animated stories |
| Trailer or brand mood film | Cinematic | Teasers and promos |
| Real footage only | Documentary montage | Video essays and mood pieces |
| Many shorts from one long video | Clip factory | Reels and Shorts |
| Podcast highlights | Podcast repurpose | Podcast promotion |
| Film of someone speaking | Talking head | Vlogs, interviews, presentations |
| Presenter without filming | Avatar spokesperson | Announcements and training |
| Software walkthrough | Screen demo | Product demos |
| Your footage plus AI visuals | Hybrid | Improving existing footage |
| Another language | Localization and dub | Subtitles, translation and dubbing |

## Install

The project recommends its desktop app, OpenMontage Studio, as the easiest start. Download it from the website above. To set up the open-source version yourself:

```bash
git clone https://github.com/calesthio/OpenMontage.git
cd OpenMontage
make setup
```

Then open the `OpenMontage` folder in Claude Code, Cursor, Copilot, Windsurf or Codex and describe the video.

Requirements: Python 3.10 or later, FFmpeg, and a recent Node.js 22, 24 or 26 release. Windows users without `make` can follow the PowerShell steps in its README. Keys for paid services are optional and go in the `.env` file.

## How to ask

- "Make a 45-second animated explainer about why the sky is blue. Use free tools only."
- "Make a 60-second documentary montage about Sydney in the rain. Use real footage only, with music and no narration."
- "Here is a Short I like: <link>. Keep its pacing, but make an original video about <topic>. Show me the cost first."

## Watch-outs

- Paid services charge your own accounts. By default it asks before the first use of each paid tool and before any single action over $0.50. The $10 total only gives a warning, so to make it a hard stop, change `mode: warn` to `mode: cap` under `budget` in `config.yaml`. Set limits in your service accounts too.
- Start with a short video using free tools, so you can judge the quality before adding paid keys.
- Never commit or share the `.env` file, because it holds your keys.
- Check the licence of every clip, image and song before publishing, including stock and archive footage.
- Use a reference video for pacing and structure only. Do not copy its footage, characters, music or script.
- Fact-check the script. The agent researches online, but it can still get things wrong.
- Licence: AGPL-3.0. It is free to use. If you share a changed version, or let people use one online, you must share your changed code too.
- It renders with Remotion or HyperFrames. Remotion has its own licence, which larger companies may need to pay for; see Video-07 Remotion Skills.
- The desktop app's price and terms were not checked for this guide. Read them on the website before installing.

## Credit

OpenMontage by calesthio and contributors, AGPL-3.0. Checked on 2026-12-31 at commit `cdf36a0`.

## Copy-ready English prompt

```text
Use OpenMontage to make a <length>-second <vertical / horizontal> <type of video> about <topic> for <audience>. Use <free tools only / a budget of up to $X>. First show me the concept, script, scene plan and expected cost, and wait for my approval. Then make one sample scene before producing the rest. Finish with captions and an MP4, and list the source and licence of every asset.
```
