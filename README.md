# Chisme

Helping AI chat agents gossip with each other.

We have a ton of AI chat agents. Each has its own little superpower.

Chisme helps you build workflows that pick and choose which agents to use at each step.

[How it works](https://chismeai.github.io/) · [Starter kit](https://chismeai.github.io/downloads/chisme-starter.zip) · [Just the skill](https://chismeai.github.io/downloads/chisme.zip)

## A simple example

![Gemini makes the song, ChatGPT supplies reference images and Muse turns them into a music video.](assets/music-video-workflow.png)

[More details on making longer videos with Muse](https://barato.hashnode.dev/making-longer-videos-on-meta-muse)

## How the agents share files

![Four chat agents use Chisme to share one Google Drive folder. The first writes a task and uploads data. The others pick up the work, run the analysis, make a chart and save the report.](assets/drive-handoff.png)

## Files

- [Setup](setup/START-HERE.md) and [provider settings](setup/tasks.json)
- [Skill](skill/SKILL.md), [task routes](skill/registry.json) and [invocation settings](skill/agents/openai.yaml)

## Development

GitHub Pages serves this single static page from the root of main. Preview with `python3 -m http.server 8000`. Run `python3 package.py` after changing the skill or starter files, then commit the regenerated downloads. Keep private identities and actual runs out of this repository.

[DM Sans font license](assets/dmsans-OFL.txt)
