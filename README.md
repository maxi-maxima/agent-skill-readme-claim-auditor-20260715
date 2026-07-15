# agent-skill-readme-claim-auditor-20260715

Audit AI agent skill README files for risky claims, missing install/license sections, and secret-handling ambiguity.

## Pain point
Developers are adding AI agents, MCP servers, browser automation, and media generators faster than teams can review their operational risks. This small CLI turns a fuzzy review task into a repeatable local check.

## Why now
July 2026 trend research showed strong interest in terminal-native coding agents, MCP tooling, Chrome DevTools MCP, agent skills, cost controls, and AI media workflows. Lightweight, local-first checkers can be adopted before teams buy heavy platforms.

## Install and run
Requires Python 3.11+ and no third-party packages.

```bash
python src/agent_skill_readme_claim_auditor.py examples/skill_README.md
```

## Example
```bash
python src/agent_skill_readme_claim_auditor.py examples/skill_README.md; echo exit=$?
```

## Roadmap
- Parse AGENTS.md and skill manifests
- Produce SARIF output
- Add configurable claim rules

## License
MIT
