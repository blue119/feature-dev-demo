# feature-dev-demo

A minimal Python repo to demonstrate the **Feature Dev** plugin workflow.

Plugin page: https://claude.com/plugins/feature-dev

External reference (upstream README in `anthropics/claude-code`):
https://raw.githubusercontent.com/anthropics/claude-code/main/plugins/feature-dev/README.md

## Run tests

```bash
python -m pip install -U pytest
pytest
```

## How to use Feature Dev (prompt examples)

From the plugin page:

```text
/feature-dev Add user authentication with OAuth
```

Or start the guided workflow:

```text
/feature-dev
```

Suggested demo prompt (fits this repo):

```text
/feature-dev Add caching to get_value with configurable TTL and clear success criteria
```

## What to look for

Feature Dev should guide you through:
1) Discovery
2) Codebase exploration (existing cache/service patterns)
3) Clarifying questions
4) Architecture design (multiple approaches + trade-offs)
5) Implementation (after explicit approval)
6) Quality review
7) Summary

(See upstream README for details.)
