# Agent Template

Reusable learning-first agent workflow for Cursor and other coding agents.

See [framework documentation](cursor-agent-framework/README.md) and [agent instructions](cursor-agent-framework/AGENTS.md) for setup, settings, and checkpoint behavior.

## Update an existing project — copy/paste prompt

Use this whenever a newer version of this repository has been merged into `main`. Open the **existing project** in Cursor, switch to Agent mode, and paste the entire block below. This updates the existing Git subtree rather than installing a second copy.

```text
Update this existing project's shared agent framework to the latest version of https://github.com/Ash31393/Agent-template.git (main), using Git subtree.

1. Inspect the project root, current branch, git status --short --branch, git remotes, recent history, and existing AGENTS.md / .cursor / agent-workflow files. Identify the actual subtree prefix from tracked files and git-subtree-dir history (commonly shared-agent-framework). Determine the original upstream and whether the subtree was imported with --squash. Do not guess if the history is ambiguous; report the issue before modifying anything.
2. If there are uncommitted changes, unresolved conflicts, or an in-progress Git operation, stop and explain how to preserve them. Never reset, discard, auto-stash, or overwrite my work. Stay on the current project branch unless I approve a different branch.
3. Fetch the upstream main branch and record the old imported revision and new upstream SHA. If the upstream is unchanged, skip the subtree pull and still check whether the active workflow files need synchronization. If the subtree is missing or is actually a submodule or ordinary copy, report that and propose the correct migration; do not silently add a duplicate.
4. Update the existing subtree using git subtree pull --prefix=<actual-prefix> https://github.com/Ash31393/Agent-template.git main, appending --squash only if that matches the established import strategy. If the upstream changes between fetch and pull, record the actual imported SHA. Stop on merge conflicts, explain the affected paths, and do not blindly choose ours/theirs.
5. Read the updated framework README, AGENTS.md, agent-workflow/AGENT_INSTRUCTIONS.md, WORKFLOW_SETTINGS.yaml, Cursor rules and specialist-agent definitions. The framework may be nested under cursor-agent-framework inside the subtree. Locate the real files rather than assuming paths.
6. Compare the updated shared instructions against the project's active root AGENTS.md, .cursor/ and agent-workflow/ files. Merge the new shared policies into the active files; a subtree pull alone does not activate Cursor rules stored only in a nested directory. Replace obsolete shared workflow instructions where appropriate, but preserve project-specific requirements, language settings, existing handoff history, completed learning checkpoints and application code. Do not copy example reports as completed work. Flag ambiguous policy conflicts for review.
7. Verify that active instructions reference the correct paths and include the latest checkpoint behavior and specialist-agent policies. Inspect git status, git diff and the subtree merge commit; run relevant existing validation checks if safe. Do not invent successful test results or add unrelated dependencies.
8. Report the branch, subtree prefix, previous/new template SHA, commands executed, changed files, preserved project customizations, checks and outstanding conflicts. Show any remaining local changes. The subtree pull may create a merge commit; disclose it. Do not commit additional changes, push, force-push, or merge into main without my approval. Continue future project work using the updated active framework instructions.
```

## Manual command reference

For an existing **squashed** subtree at the standard prefix, with a clean working tree:

```bash
git status --short --branch
git log --all --grep='git-subtree-dir: shared-agent-framework'
git subtree pull --prefix=shared-agent-framework https://github.com/Ash31393/Agent-template.git main --squash
git status --short --branch
```

Use the project's actual prefix and original squash strategy; omit `--squash` for a non-squashed import. Authenticate to GitHub using your existing credentials. After pulling, reconcile the active project workflow files as described above. Do not use `git subtree add` to update a subtree that already exists.
