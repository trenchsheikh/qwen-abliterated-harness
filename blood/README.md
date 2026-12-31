# Experimental Blood CLI for Windows x64

Blood 0.0.29 handles the console, planning, local Ollama JSON requests, release lookup, evidence limits and citation checks. Windows curl handles HTTP and HTTPS. General web research also uses uv and a small Python DDGS adapter. The GitHub release path does not use Python.

## Build

Tested on Windows x64 with Blood 0.0.29 and LLVM 19.1.7. Install the [native Windows toolchain](https://github.com/anomalyco/blood/blob/HEAD/docs/windows-bootstrap.md). Make sure Blood, uv and the required Clang and lld-link are available. Run these commands from the trusted `blood` directory in PowerShell.

```powershell
blood check
blood lint
blood test
blood build harness.main -o research.exe
.\research.exe
```

Start Ollama with the model described in the [parent README](../README.md). Use `/release ollama/ollama` for a direct public GitHub lookup, type a public question for web search or enter `/exit`. For a single task run `.\research.exe "What is a solar eclipse?"`. The interactive console stops after 50 turns.

## Boundaries

Only submit public questions. Search providers receive queries, which may include the original question. GitHub receives the requested public repository. Search retrieves snippets only, with one retry when coverage is low and up to five results. The local model can misinterpret evidence. Citation checks only validate bracketed source IDs. Inspect the URLs.

No model output is executed. The program starts fixed tools with argument vectors. Run from a trusted project directory. The Python console in the parent directory remains available for `/blood` reference-assisted drafts.
