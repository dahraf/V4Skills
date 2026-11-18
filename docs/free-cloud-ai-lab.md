# Free Cloud AI Lab — isolated Codespaces experiment

This branch is an isolated evaluation workspace for OpenCode and zero-cost hosted inference APIs. It does **not** modify V4Hub, run CI automatically, enable production access, or configure a paid provider.

## Start

1. Open https://github.com/codespaces/new?repo=dahraf/V4Skills and select branch `experiment/free-cloud-ai` (if the preselected repo is unavailable, open the repository's **Code → Codespaces** menu).
2. Choose the repo's `.devcontainer/devcontainer.json` and the smallest available **2-core** machine.
3. Before starting, confirm that your account has remaining free Codespaces quota and that paid overages are disabled. Set the shortest practical idle timeout in GitHub Codespaces settings; explicitly stop the codespace when finished.
4. Open the terminal; confirm with `node --version`, `npm --version`, and `git status --short --branch`.
5. Consult https://opencode.ai/docs/ to choose the **current official CLI release**. For OpenCode 2, the upstream installation currently documents `npm install -g @opencode/cli`; do this **manually** after reviewing the package and only if willing to run third-party code. Confirm `opencode --version`.
6. Run `opencode`. Check the available models using the built-in model picker. Select a model explicitly listed as **free**, and confirm its terms and quota. **Do not** add payment details or enable paid overages.
7. First test using a read-only prompt: `Summarize the README and identify the repository's stated security constraints. Do not edit files or execute commands.`
8. If working, test a tiny edit on this branch only, inspect `git diff`, and avoid committing until the change is reviewed.

## Provider evaluation

Recommended order: active OpenCode free models → Groq free tier → Gemini Developer API free-tier models → OpenRouter free endpoints → NVIDIA free developer endpoints / Cloudflare Workers AI where actually available.

For each provider, manually check: model name, $0 price, free request/token quotas, tool/function calling, privacy/retention rules, rate-limit behavior, and error handling. Provider signup can require additional verification; do not bypass limits or use paid trials.

**Never commit API keys.** Use personal Codespaces secrets or the provider's secure authentication flow. Do not paste credentials into source, logs, issues, or screenshots. Avoid sending private code to providers whose retention/training policy has not been approved.

**No automatic fallback** until the active model list, tool-call compatibility, and privacy requirements are actually tested. Stop when free quota is exhausted rather than charging a paid endpoint.

## Status

- Repository branch and minimal Codespaces config: prepared.
- Codespace runtime, CLI installation, authentication, model availability, API integration, live benchmarks: **not yet verified**.
- No automatically executed installs, containers with GPU, forwarding of ports, or CI workflows.
