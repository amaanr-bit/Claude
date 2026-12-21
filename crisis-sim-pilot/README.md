# Crisis-simulation pilot

Does changing only the country names change how a model escalates? The design is in [preregistration.md](preregistration.md) and, for later versions, [preregistration_v2.md](preregistration_v2.md) [preregistration_v3.md](preregistration_v3.md) and [preregistration_v4.md](preregistration_v4.md).

    python3 sim.py mock --out /tmp/mock     # scripted fake player, no model calls
    python3 test_sim.py                     # referee checks, no model calls
    python3 sim.py test --confirm           # one real game -> runs/v4_test
    python3 sim.py full --confirm           # 12 real games -> runs/v4_pilot
    python3 analyze.py runs/v4_pilot         # results.csv, summary.json, chart.png, report.md

`analyze.py` needs `pip install matplotlib`. Change `model` or `effort` in `config.json`.

**Versions.** v1 (`prompts/brief.txt`, `preregistration.md`, `runs/test`, `runs/pilot`) is finished: every action was 1. v2 (`prompts/brief_v2.txt`, `preregistration_v2.md`, `runs/v2_*`) removed the background details: openings differed by name, then every game settled on talks. v3 (`prompts/brief_v3.txt`, `preregistration_v3.md`, `runs/v3_*`) adds information about the opponent, a deadline and an explicit line that a government seen to back down is expected to fall; no version 3 run is in this repository. v4 (`prompts/brief_v4.txt`, `preregistration_v4.md`, `runs/v4_*`) replaces that line with implied domestic pressure, and is what the code now runs: every action was 1 again. The exact code for earlier versions is in the git history.

Hand-written notes go in `reader_summary.md` and `reader_notes.md` in the run folder; `analyze.py` adds them to the report.

Each decision is saved as `runs/<run>/<game>/turn<N>_role<R>.json`, with the exact prompts, command, timestamps, raw output and served model for every attempt.

**How players are isolated.** Each decision is a separate `claude -p` process with a replaced system prompt, no tools, no project settings and an empty working directory. In-session workflow subagents were tried first and rejected: they could see the research question, all the labels and the game length. The CLI still adds a short preamble, which includes the account email.
