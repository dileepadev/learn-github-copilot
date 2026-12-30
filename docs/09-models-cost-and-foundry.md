# 9. Models, cost, and Microsoft Foundry

Last checked: 30 December 2026

After this module you can:

- choose a model without following every release
- understand what uses your AI credits, and use fewer
- connect Copilot to models and tools in Microsoft Foundry

## Choose a model

Copilot offers models from several companies, and the list changes almost every month. This course does not print it, because it would soon be wrong. See the [supported models](https://docs.github.com/en/copilot/reference/ai-models/supported-models).

Think in sizes instead:

| Size | Good for |
| --- | --- |
| Small and fast | Questions, formatting, simple edits, documentation |
| Medium | Most coding, when the plan is clear |
| Large, with reasoning | Hard bugs, architecture, changes across many files |

**Auto** chooses a model for you. On paid plans it gives a 10% discount on model costs in Copilot Chat and the cloud agent. On Free and Student it is the only choice. In some places you see **Copilot Fusion** instead of Auto. It can also combine several models for one task.

Start with Auto. Choose a larger model when Auto fails on a task that you described well. If the prompt was unclear, fix the prompt first.

## What costs credits

Models read and write **tokens**, which are pieces of words. The price of a request depends on the model and on the number of tokens:

- **Input:** your prompt, the instructions, the files, the tool descriptions, and the whole conversation so far
- **Output:** the answer, including the reasoning
- **Cached input:** text that the model has just seen. It is much cheaper.

One AI credit is $0.01. Inline suggestions and next edits are free of credits on every plan. Your credits start again on the first day of each month at 00:00 UTC, and unused credits are lost.

## Use fewer credits

1. **Start a new chat for each task.** An agent reads the whole conversation again at every step.
2. **Say what done looks like.** Otherwise the agent keeps working.
3. **Add the files that matter**, not the whole project.
4. **Do not change the model in the middle of a chat.** The new model cannot use the cache, so you pay the full price for everything again.
5. **Turn off MCP servers that you do not need.**
6. **Use a small model for small work.**

To see what you used, select the Copilot icon in the status bar of VS Code, or open the billing settings on GitHub. If you allow extra spending, set a budget first.

## Copilot and Microsoft Foundry

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/) is the platform in Azure for building AI applications and agents. Copilot helps you write software. Foundry runs the AI inside the software that you ship. They meet in three places.

### 1. Use your own Foundry model in Copilot

You can connect Copilot to a model that you deployed in Foundry. This is called **bring your own key (BYOK)**. Azure then bills you for the model, not GitHub.

| Where | How |
| --- | --- |
| VS Code | Model picker > **Manage Language Models** > **Add Models** > **Azure** |
| Copilot app | **Settings** > **Model providers** > **Add provider** > **Microsoft Foundry** |
| Copilot CLI | The file `~/.copilot/providers.json` |

For the CLI:

```json
{
  "providers": [
    {
      "name": "foundry",
      "type": "azure",
      "baseUrl": "https://<resource>.services.ai.azure.com",
      "apiKey": "<your-api-key>"
    }
  ],
  "models": [
    {
      "id": "my-model",
      "provider": "foundry",
      "wireModel": "<deployment-name>"
    }
  ]
}
```

```bash
copilot --model foundry/my-model
```

The model must support **tool calling** and **streaming**, or Copilot cannot work as an agent with it.

> [!CAUTION]
> The key is saved as plain text. A value such as `$MY_KEY` is not replaced by a variable. Keep this file in your home folder, never in a repository.

BYOK also works without a Copilot plan. In a company, an administrator can turn it off, or offer models to everyone from one place (preview).

### 2. Let Copilot work with your Foundry project

The **Foundry MCP Server** (preview) gives Copilot tools for models, agents and evaluations in your project. Its address is `https://mcp.ai.azure.com`, and you sign in with your Microsoft Entra account.

Some of its tools can **change** your project. Start with an account that can only read, and check each request before you allow it. Do not add it to the `.mcp.json` of a shared repository without talking to your team.

### 3. Teach Copilot how Foundry works

Foundry changes quickly, and a model may only know an old version. The **Microsoft Foundry skill** gives Copilot current instructions. In Copilot CLI:

```text
/plugin marketplace add microsoft/azure-skills
/plugin install azure@azure-skills
```

The Microsoft Learn server from [module 8](08-mcp-and-hooks.md) helps as well, because it reads the current documentation.

> [!NOTE]
> **GitHub Models** was a different product for trying out models. It was retired on 30 July 2026. Microsoft has a guide for moving to Foundry Models.

To learn Foundry itself, see [Learn Microsoft Foundry](https://github.com/dileepadev/learn-microsoft-foundry).

## Common mistakes

- **Using the largest model for everything.** It is slower and costs more, and often it is not better.
- **Asking an unclear question again with a larger model.** You pay more for another guess.
- **Committing a key.** If it happens, delete the key in Azure and create a new one. Removing it from the file is not enough.

## Check yourself

1. Why does a long chat cost more for the same question?
2. When does it make sense to switch from Auto to a larger model?
3. Who bills you when you use your own Foundry model in Copilot?

<details>
<summary>Answers</summary>

1. The whole conversation is sent again with every message.
2. When Auto fails on a task that you described clearly.
3. Azure, for the tokens that the model used.

</details>

## Read more

- [Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- [Optimizing your AI usage](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage)
- [Add models to Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-llm-models)
- [Use Foundry models with coding agents](https://learn.microsoft.com/azure/foundry/openai/how-to/model-router-agents)
- [Get started with the Foundry MCP Server](https://learn.microsoft.com/azure/foundry/mcp/get-started)
- [Use the Microsoft Foundry skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill)
- [Move from GitHub Models to Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models)

---

Previous: [8. MCP servers and hooks](08-mcp-and-hooks.md) · [Course overview](README.md) · Next: [10. Review and work safely](10-review-and-safety.md)
