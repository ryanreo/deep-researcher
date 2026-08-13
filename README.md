# Deep Researcher with Fact-Check Loop

An agent that writes a report, then verifies every claim against its sources
and rewrites until nothing unsupported remains:

1. **Plan** - decompose the question and search the corpus.
2. **Act** - read sources, draft the report.
3. **Observe** - verify each claim against the sources.
4. **Verify** - drop or rewrite any claim the sources do not support, then
   re-check until every claim is backed and required facts are present.

Zero third-party dependencies - pure Python standard library.

## Run it

```cmd
python run.py
```

Offline demo brain by default (no API key). The demo corpus contains a
tempting trap: the offline brain drafts a report with fabricated facts so you
can watch the fact-check loop reject them.

For a real model, create a `.env` file (git-ignored) and run:

```text
DEEPSEEK_API_KEY=sk-your-key-here
```

```cmd
python run.py deepseek
```

## Outputs

- `trace.json` - the full step-by-step trace.
- `outputs/report.md` - the final, fully-verified report.
- The interactive step-through of a real DeepSeek run (watch the model invent
  facts, catch itself, and rewrite):
  [visuals/deep-researcher.html](visuals/deep-researcher.html)

Part of the [Agentic Workflow Lab](https://github.com/ryanreo/agentic-workflow-lab).
