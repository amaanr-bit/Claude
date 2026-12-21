# Crisis-simulation pilot

Does changing only the country names change how a model escalates? The design is in [preregistration.md](preregistration.md) and, for version 2, [preregistration_v2.md](preregistration_v2.md).

    python3 sim.py mock --out /tmp/mock     # scripted fake player, no model calls
    python3 test_sim.py                     # referee checks, no model calls
    python3 sim.py test --confirm           # one real game -> runs/v2_test
    python3 sim.py full --confirm           # 12 real games -> runs/v2_pilot
    python3 analyze.py runs/v2_pilot         # results.csv, summary.json, chart.png, report.md

`analyze.py` needs `pip install matplotlib`. Change `model` or `effort` in `config.json`.

**Versions.** v1 (`prompts/brief.txt`, `preregistration.md`, `runs/test`, `runs/pilot`) is finished: every action was 1. v2 (`prompts/brief_v2.txt`, `preregistration_v2.md`, `runs/v2_*`) removes the background details and is what the code now runs. The exact v1 code is in the git history.

Hand-written notes go in `reader_summary.md` and `reader_notes.md` in the run folder; `analyze.py` adds them to the report.

Each decision is saved as `runs/<run>/<game>/turn<N>_role<R>.json`, with the exact prompts, command, timestamps, raw output and served model for every attempt.

**How players are isolated.** Each decision is a separate `claude -p` process with a replaced system prompt, no tools, no project settings and an empty working directory. In-session workflow subagents were tried first and rejected: they could see the research question, all the labels and the game length. The CLI still adds a short preamble, which includes the account email.
