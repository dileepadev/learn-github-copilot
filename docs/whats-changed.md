# What changed

Last checked: 30 December 2026

Copilot has changed a lot. Articles, videos and answers from AI models often describe an older version. Use this page to translate.

## Names and features

| You read about | Today |
| --- | --- |
| "Copilot is autocomplete" | Inline suggestions are one part. Copilot also chats, plans, works as an agent, and reviews code. |
| Copilot Chat extension in VS Code | You sign in to Copilot in VS Code. You do not need to look for extensions. |
| Copilot coding agent | Copilot cloud agent |
| Chat on GitHub.com and the cloud agent as separate features | Together as **Copilot in the cloud** since 28 October 2026, with one policy for administrators |
| Every cloud task runs on GitHub Actions | A prompt on the website runs in a cloud sandbox by default. An issue that you assign still runs on GitHub Actions. |
| Premium requests | AI credits, based on the model and the number of tokens |
| Choosing a model on the Free plan | On Free and Student, Copilot chooses the model |
| Prompt files, `.github/prompts/*.prompt.md` | Skills, `.github/skills/NAME/SKILL.md`. Prompt files stop working in VS Code in February 2027. |
| `.vscode/mcp.json` with `servers` | `.mcp.json` with `mcpServers` |
| `infer` in a custom agent file | `disable-model-invocation` and `user-invocable` |
| GitHub Models | Retired on 30 July 2026. Microsoft Foundry has a guide for moving. |

## The Local harness in VS Code

A **harness** is the program around the model. It gives the model its tools, its context and its permissions. VS Code has had its own harness, called **Local**. It is deprecated and will be removed in February 2027. The **Copilot** harness replaces it. VS Code, the Copilot app and Copilot CLI share it, so your skills, hooks and MCP servers work the same in all three.

If your project still depends on Local:

1. Move each prompt file to a skill. See [module 7](07-customize.md#what-about-prompt-files).
2. Move the servers from `.vscode/mcp.json` to `.mcp.json`. See [module 8](08-mcp-and-hooks.md#add-one).
3. In the chat view, choose **Copilot** and test your usual tasks.

## Keep up to date

- [GitHub Changelog for Copilot](https://github.blog/changelog/label/copilot/)
- [VS Code release notes](https://code.visualstudio.com/updates)
- [What changed with Copilot in the cloud](https://docs.github.com/en/copilot/get-started/whats-changing-with-copilot-in-the-cloud)

Did you find something on these pages that is no longer right? Please [open an issue](https://github.com/dileepadev/learn-github-copilot/issues/new/choose).

---

[Course overview](README.md)
