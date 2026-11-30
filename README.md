# First study: warming

A first real study run through the [science factory](https://github.com/open-science-pillars/science-factory), on GitHub, with every act by a person a pull request, a merge or a comment here.

The question: does the global surface temperature record show that the rate of warming since about 2010 to 2015 is faster than the rate from about 1970 to 2010, by more than natural year-to-year variation would explain?

This repository holds plans, records, checksums and findings. It holds no data: working data stays on the machine that explores it, and the fresh data stays at its source until the opening. The factory's definition and tools are a copy pinned in `factory-pin.yaml`, and come up to date by pull request.

What waits on a person, and the standing of each act (practice; merge found, people not verified; verified), are shown by `uv run tools/waiting.py` and `uv run tools/sf.py status --study studies/<name>`.

Requests are written by agents and opened by the repository's own GitHub App, so the pull request names the agent as its author; a person reviews, approves and merges, and that merge is the act.
