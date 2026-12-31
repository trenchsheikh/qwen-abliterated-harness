# Qwen Local Harness

The [experimental native Blood CLI](blood/README.md) supports research and release lookups. The Python console below remains available and includes the `/blood` draft command.

A Windows PowerShell research console for an existing local Ollama model. No paid API keys, Docker or hosted inference required.

## Run

Install Ollama and uv for Windows. Start Ollama, then use `ollama list` to check for `huihui_ai/qwen3-abliterated:4b`. If missing, download it once with `ollama pull huihui_ai/qwen3-abliterated:4b`. The model is separate and subject to its own terms.

From this directory in PowerShell:

```powershell
uv run --no-project --python 3.12 --with ddgs python -u .\qwen_harness.py
```

uv provides Python 3.12 and ddgs. Windows PowerShell handles authenticated TLS connections to the public GitHub API without a GitHub token. Ollama must listen at 127.0.0.1:11434.

Ask a public question, for example "Compare solar and wind power storage needs." For latest GitHub releases, include owner/repo and the word release. Use /demo for a public Ollama release example or /exit to quit. The --demo startup option runs the same example before interactive mode.

## Limits and privacy

Qwen plans up to two searches. Invalid plans fall back to the question. A coverage check can add one follow-up. Up to two public GitHub release lookups and five ranked sources feed a 4096-token local model context. Search snippets can be incomplete or stale. The program never runs model commands or opens result links.

Search providers receive queries, potentially including your original question. GitHub receives repository names. Use public information only. The harness saves only synthetic demo reports beside the script. Interactive questions are not written to reports.

Check claims at the printed URLs. The citation check covers source identifiers, not factual accuracy. Qwen may omit changes or mistake a short excerpt for a complete list. API rate limits or search failures can reduce coverage.

## Blood source drafts (experimental)

In the Python console, try `/blood Write a public function twice taking x: u64 and returning x + x as u64.`

Only this mode fetches the [official Blood language reference](https://github.com/anomalyco/blood/blob/HEAD/skills/blood/references/language.md) over Windows HTTPS. The question stays local. The harness selects a syntax example and two sections by keyword overlap for Qwen. Bracketed references identify the supplied context. They do not establish correctness. If retrieval fails, generation stops.

By default the harness displays drafts only. Set `QWEN_BLOOD_COMPILER` to the absolute path of a trusted `blood.exe` to enable an optional 20-second `blood check --frozen` in a fresh temporary package. Only a single small public u64 arithmetic function with a one-letter argument is eligible. Other drafts remain unchecked. No generated program is executed. Use `--blood-demo` for a fixed local demonstration with a synthetic report.
