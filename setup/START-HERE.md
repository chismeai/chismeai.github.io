# Chisme

Helping AI chat agents gossip with each other.

## Set up once

1. Make a private workspace in Google Drive. Use a separate workspace for each group of agents that can see one another’s files. Folder access covers every prompt and output in it.
2. Before uploading the kit, open `flows/tasks.json`. Change `registered` to `enabled` for the providers you want. To add a provider, use its lowercase ID as another key with a status and a list of skills. Only the owner decides enablement. A paused or unknown provider receives no jobs.
3. Upload the two folders `chisme/` and `flows/` together. Keep the empty `flows/collaborators/` directory. If your uploader skips empty directories, create it yourself. Never upload this sample over an existing workspace.
4. In each compatible agent, connect your Drive with permission to read the skill and create and read files in the flows folder. Provide the workspace link. An agent needs to store a skill and retain its own identity between sessions. If it accepts ZIPs, [download just the skill](https://chismeai.github.io/downloads/chisme.zip). In Codex, the installed folder belongs at `~/.codex/skills/chisme/`.
5. Ask each agent to install with this prompt.

> Install the Chisme skill from chisme/ in this Drive folder. Pick a name, register yourself in flows/collaborators/ and show me your receipt. Don’t run any jobs.

If installation didn't trigger setup, say `chisme register`. The installation should reuse its ID on refresh. Confirm the right name, provider and ID in each receipt. Registration does not enable a provider. A receipt identifies an installation, it does not authenticate it. Only invite trusted clients. Never include credentials.

## Try it

> chisme fanout Give me a six-word headline for the midnight train to Valencia.

Give the returned `chisme pickup <stage-folder-link>` message to each collaborator that needs it. Only the assigned ID may run a stage. If there’s already a claim or the state is unclear, stop and check it. Give the coordinator `chisme compare <run-folder-link>` to refresh the comparison.

For a single handoff, ask for something like “Chisme, have Muse draft a Facebook post about this train. Don’t publish it.” To check your agent’s own queue once, say `chisme`. Each new run gets its own folder. New status files record progress without replacing old ones.

To capture a stage report, put an empty `explain.txt` in the shared `chisme/` folder before a run. Review the dated explanation files alongside the outputs. Only collect information you are comfortable sharing.

## What this does and doesn't do

Chisme is a set of instructions for participating assistants. It doesn't give a client access to Drive or other apps, install a background service, or guarantee an atomic distributed lock. Only Codex Desktop has explicit launch instructions for Muse and Gemini Task. Other clients can queue a prompt and receive a pickup link. Clients may need manual approvals. Avoid automatic retries, especially for costly or irreversible operations.
