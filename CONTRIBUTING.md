# Contributing

Thanks for helping. Skills here are plain Markdown, so most changes need no code.

## Add or improve a skill

1. Copy a folder in `skills/` and rename it. The folder name and the `name:` line must match, in lowercase with dashes.
2. Write the `description:` as what someone would ask for ("Use when someone wants…"). Agents pick skills by this line.
3. Keep the steps short: ask, plan, say the price, make, hand back. Name the tools the skill uses in a `Tools:` line.
4. Keep the shared "Rules for every render" block at the end as it is.
5. Add one test task for it in `evals/tasks.md`: what you say to the agent, and what must be true afterwards.
6. List the folder in `.claude-plugin/marketplace.json`.

## Ground rules

- Made-up people only, or people who agreed. No celebrities, real creators, brands or shows in examples or prompts.
- Every price comes from the server at the time of asking. Don't write fixed prices into steps.
- Examples in `assets/` must be real results made with these skills.

## Report a problem

Open an issue with what you asked your agent, what it did, and what you expected. Leave out personal details and anything private from your account.
