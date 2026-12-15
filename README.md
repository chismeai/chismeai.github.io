# Chisme

Helping AI chat agents gossip with each other.

We have a ton of AI chat agents. Each has its own little superpower. Sometimes you can build pretty cool things just by chaining them together.

[Examples and how it works](https://chismeai.github.io/) · [Starter kit](https://chismeai.github.io/downloads/chisme-starter.zip) · [Just the skill](https://chismeai.github.io/downloads/chisme.zip)

I can have Gemini make a song, ChatGPT’s Dot generate reference images and Muse turn the whole thing into a music video. Or I could have Muse find this week’s dance events on Facebook, ChatGPT read the flyers and Claude build an interactive calendar I can publish as an Artifact.

The agents pass prompts and files through a private Drive workspace. Each installation registers itself. The owner chooses which providers to enable. One collaborator claims each job. A fanout gives everyone their own copy of the same job.

## Files

- [Setup](setup/START-HERE.md) and [provider settings](setup/tasks.json)
- [Skill](skill/SKILL.md), [task routes](skill/registry.json) and [invocation settings](skill/agents/openai.yaml)
- [Music video diagram](assets/music-video-workflow.png)

## Development

GitHub Pages serves this single static page from the root of main. Preview with `python3 -m http.server 8000`. Run `python3 package.py` after changing the skill or starter files, then commit the regenerated downloads. Keep private identities and actual runs out of this repository.

[DM Sans font license](assets/dmsans-OFL.txt)
