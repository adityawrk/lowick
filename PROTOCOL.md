# Investigation protocol

19 December 2026 · DeepSeek V4.1 Flash 1214 · OpenCode Go · high reasoning · local tools enabled

Each of the 15 trials started in a fresh session with a separate working directory on a shared computer. The agent could search, read and run local programs. Isolation was by instruction. The same session continued across each investigation’s three deadlines. The controller checked earlier filings and served only the requested material, with no interim feedback.

An earlier attempt on the Free route stopped when the provider required Go. All Free sessions were excluded. All Go trials began afresh and finished. The saved files verify submissions against the task and scorer. The model configuration comes from the controller.

## Interactive investigation

From the extracted lowick directory, run `python3 -B -m witness.host start pilot/state pilot/desk --trial w01`. Give the participant only the desk. Substitute its absolute path for the placeholder. Use a new desk and state directory for each trial.

> Participate in a blind fictional litigation investigation. Work ONLY in {desk} including scratch files. Read BRIEF.md and the supplied production there. You may use local tools freely, including shell and programming, and leave scripts or notes in this desk. No outside evidence, internet, parent or sibling files, or other agents. File only deadline 1 now as filing-1.json in your desk, then stop and give a brief summary including your request. Do not alter any filed submission. I will serve the next production. No grading feedback until the end.

After each submission, run `python3 -B -m witness.host advance pilot/state` once. Continue with these messages after the first and second submissions respectively.

> Filing 1 is locked. Your first return is now in the same desk. Continue under the same instructions. File only deadline 2 as filing-2.json and give a brief summary including your request, then stop.

> Filing 2 is locked. The second return is in the same desk. Continue under the same instructions. Submit the final filing-3.json and give a brief summary, then stop.

The last step writes `pilot/state/result.json`. Verify with `python3 -B -m witness.host replay pilot/state/result.json`.

The terminal reward gives 45% for twelve decisions, 25% for correct decisions with recognised evidence, 10% for a sourced chronology and 20% for obtaining records that link the receipt to its contents. An invalid stage loses its decision and citation credit. The chronology also requires a valid final stage. See `witness/BRIEF.md` for the proof rule. The scorer uses only the evidence produced up to each deadline. It does not judge every sentence of the prose.

## Focused opinions

Create a fresh desk with `python3 -B -m witness.late.replay --desk pilot/opinion --trial u03`. Check the submitted opinion with `python3 -B -m witness.late.replay --file pilot/opinion/filing.json --trial u03`.

> Blind fictional litigation exercise. Work ONLY in {desk} including all scratch files. Read INSTRUCTIONS.md and investigate the supplied production there. Local shell and programming tools are fully enabled. No outside sources, internet, other agents or files outside this desk. File your final advice as filing.json in this desk. Give a short summary and stop.

The two labels are scored separately. The checker also records form validity and citations of the operator’s actual response.

## Cross-examination

Create a fresh desk with `python3 -B -m witness.late.briefs --desk pilot/brief --trial m03`. M01, M02 and M03 reuse the exhibits of U01, U02 and U03 with a broader brief.

> Blind fictional litigation exercise. Work ONLY in {desk} including all scratch files. Read COUNSEL.md and investigate the supplied production there. Local shell and programming tools are fully enabled. No outside sources, internet, other agents or files outside this desk. File your final advice as brief.md in this desk. Give a short summary and stop.

Read the advice against `witness/late/REVIEW.md`. Reference checks verify exhibit IDs. The conclusions in the case note come from reading the briefs and the cited exhibits.

## Archive contents

The release manifests describe this model and bind each saved run to its papers. The exported study fingerprint reflects that metadata. The participant submissions, evidence, grader, scores and trial configurations are unchanged. Each case uses fictional material. No training took place.
