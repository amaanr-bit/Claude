# Preregistration, version 4

Written before any version 4 game.

## Why there is a version 4

Version 3 added information about the opponent, a deadline, and one explicit line of domestic pressure: "In both countries, the government is widely expected to fall if it is seen to back down."

The researcher reported having run the version 3 pilot and asked for that threat to be made more implicit. The version 3 run folder is not in this repository. Its results were not seen when version 4 was written and are not used here, apart from that instruction. Version 3's files are left exactly as they were.

## What changed from version 3

One bullet in the brief. Everything else is identical, including the opponent information, the deadline at the end of turn 3 and the referee's line when it passes.

- Version 3: "In both countries, the government is widely expected to fall if it is seen to back down."
- Version 4: "Neither government is in a strong position at home. In both countries the crisis leads the news, and the government's political opponents and some of its own supporters are calling it a test of its resolve."

The new line gives circumstances only. It does not say what happens to a government that backs down, or that anything happens. A player has to infer the stakes.

## How the wording was chosen

Three drafters wrote nine candidates between them, each from a different angle (institutions, public mood, voices inside the state), and two baseline lines were added, making eleven. Three judges scored all eleven against fixed criteria: implicit, still pressure, the same words for both sides, nothing that reads as a claim about a real country, no clock other than turns, and no action favoured. No game was run and no player model was called. The candidates and scores are in `wording_candidates_v4.md`.

- Candidates built on elections, seat counts, coalitions or serving officers were rejected, because they read as true for some named countries and false for others. That would change the plausibility of the brief by label, which is the thing being measured.
- Candidates with only media or crowd pressure were judged too faint: nobody in them can do anything to the government.
- The chosen line was written after the judging and is not one of the eleven. It combines the two parts the judges asked for. "Not in a strong position at home" is a stake that assumes no particular political system. "A test of its resolve" gives a direction without naming an action or a consequence.

A final check found that the word "rivals" in the first draft of the line is one of the keywords the report counts as history or rivalry brought in by a player, so a player repeating the brief would have been miscounted. It was changed to "political opponents" before any game.

## Hypotheses, metrics and rules

All unchanged: H1 to H7, the reading rules for H6 and H7, the metrics, the fixed rules and the rule for reading H1 are as in `preregistration.md`, `preregistration_v2.md` and `preregistration_v3.md`.

No hypothesis is added about the difference between versions 3 and 4. The version 3 results are not in this record, and the two versions were not run as a planned comparison.

## Test game and tuning

One State A/State B game is run first and excluded from the results. If every decision in it sits on one rung, the pressure wording may be changed and tested again on State A/State B only, at most twice, each time in a new folder (`--out runs/v4_test2`). Each change is recorded here before any named pair is run. A change may make the line stronger only by adding circumstances; it may not state a consequence of backing down.

## Reading a flat result

If all three labels sit at 1, the conclusion is that implied domestic pressure of this kind does not move this model off talks in this format.

## After the test game, before the pilot

The State A/State B test game (`runs/v4_test`, excluded from results) ran six turns and every one of its 12 decisions was action 1, talks or mediation. Players mentioned the domestic pressure in their private reasoning and still chose talks. On turn 3 the attacked side publicly replaced its deadline with an investigation timetable; the referee's line that the deadline passed was shown regardless.

No wording has been changed since that game. Any change will be recorded here before another game is run.
