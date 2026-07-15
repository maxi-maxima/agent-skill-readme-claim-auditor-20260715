# agent-skill-readme-claim-auditor-20260715

审查 AI Agent Skill 的 README，发现夸大承诺、安装/许可证缺失和密钥处理表述风险。

## 解决的痛点
AI Agent、MCP Server、浏览器自动化和 AI 多媒体生成正在快速进入开发流程，但很多团队缺少可重复、可本地运行的风险检查。这个 CLI 把模糊的人工审查变成可自动化的检查。

## 为什么现在值得做
2026 年 7 月的趋势调研显示，终端原生 Coding Agent、MCP 工具、Chrome DevTools MCP、Agent Skills、成本控制和 AI 媒体工作流都在升温。轻量、本地优先的检查器能在团队引入大型平台前先落地。

## 安装与运行
需要 Python 3.11+，不依赖第三方包。

```bash
python src/agent_skill_readme_claim_auditor.py examples/skill_README.md
```

## 示例
```bash
python src/agent_skill_readme_claim_auditor.py examples/skill_README.md; echo exit=$?
```

## 路线图
- 解析 AGENTS.md 与 skill manifest
- 输出 SARIF
- 支持自定义规则

## 许可证
MIT
