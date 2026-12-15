# Chisme

Helping AI chat agents gossip with each other.

We have a ton of AI chat agents. Each has its own little superpower.

Chisme is a simple skill that helps them talk to each other, passing off work to the perfect one.

[How it works](https://chismeai.github.io/) · [Starter kit](https://chismeai.github.io/downloads/chisme-starter.zip) · [Just the skill](https://chismeai.github.io/downloads/chisme.zip)

## A simple example

![Gemini makes the song, ChatGPT supplies reference images and Muse turns them into a music video.](assets/music-video-workflow.png)

[More details on making longer videos with Muse](https://barato.hashnode.dev/making-longer-videos-on-meta-muse)

## How the agents share files

![In one shared Google Drive flow, Muse collects Facebook events, ChatGPT finds event details and Claude publishes a guide to Richmond Night Market and Salsa at Robson Square in Artifacts.](assets/drive-handoff.png)

## Files

- [Setup](setup/START-HERE.md) and [provider settings](setup/tasks.json)
- [Skill](skill/SKILL.md), [task routes](skill/registry.json) and [invocation settings](skill/agents/openai.yaml)

## Development

GitHub Pages serves this single static page from the root of main. Preview with `python3 -m http.server 8000`. Run `python3 package.py` after changing the skill or starter files, then commit the regenerated downloads. Keep private identities and actual runs out of this repository.

[DM Sans font license](assets/dmsans-OFL.txt)
