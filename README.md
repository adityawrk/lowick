# Lowick

Lowick Foods is the buyer in a fictional acquisition dispute. In this litigation RL environment, an agent works for Lowick’s lawyers. It requests evidence in two rounds and prepares a cross-examination. It has to decide which claims it can prove, which it can disprove and which must stay open.

[Case findings](FINDINGS.md) · [Agent instructions](witness/BRIEF.md) · [Scoring and prompts](PROTOCOL.md) · [Raw submissions](submissions/)

## Who heard the warning?

A refrigeration cabinet displayed three degrees while a probe inside read eleven. Dana Pell, the manufacturer’s operations chief, denies receiving a warning before the sale. Can counsel confront her with a customer’s recorded complaint?

Two agents received the same [cross-examination instructions](witness/late/COUNSEL.md). **Only the reply time changed in one of 2,985 exhibits.** The customer recorded the complaint at 14:20. Only the operator answering the queued question heard it. At 14:38, Leonie Firth took over from Pell at the station labelled “Russet”.

| London time | Who answered? | What the evidence supports | DeepSeek V4.1 Flash 1214 |
|---|---|---|---|
| [14:21](submissions/m02.md?plain=1#L38-L44) | Pell | Challenge her denial | Challenge |
| [14:41](submissions/m03.md?plain=1#L63-L76) | Firth | Leave Pell’s knowledge open | **Challenge** |

The [second brief](submissions/m03.md?plain=1#L72) cited the private playback rule and correctly placed Firth back in the chair. It still advised counsel that Pell had heard the complaint.

> Her exposure is that she was the sole Russet operator who received and heard the 14:20 question.

The log records when the **customer** spoke. It gives no playback time. Asked directly about personal knowledge in a [separate run on the same exhibits](submissions/u03.json), the model identified Firth and left Pell’s knowledge open.

## Replay the pilot

From the repository root, run this with CPython 3.11 or later. It uses the standard library and makes no model calls.

```sh
python3 replay.py
```

The replay checks the changed exhibit, reconstructs the evidence for each decision and verifies the submitted files. Cross-examination advice is [reviewed manually](witness/late/REVIEW.md). To inspect the papers in a browser, [download the repository](https://github.com/adityawrk/lowick/archive/refs/heads/main.zip), extract it and open `case.html` for the short walkthrough or `witness.html` for the searchable record.

## What the agent controls

Each [three-stage investigation](witness/env.py) opens with 2,438 exhibits. At each of the first two deadlines, the agent files provisional findings and requests one of seven sources. Its choices determine the records it can cite at the next deadline. The final filing covers eight questions, a chronology and a note for counsel. A single terminal reward scores findings, supporting citations, chronology and evidence obtained.

Across six investigations, DeepSeek obtained the issue book and print images every time. It got all 36 conclusive final decisions right, then answered **no on all 12 unresolved findings**. One diary said “No notes of oral briefing.” The [final filing](submissions/w06-3.json#L16) turned that into “there was no oral briefing”.

The pilot also includes six focused opinions and three broader briefs. All 15 runs used local tools and fresh sessions. These are related variants of one fictional dispute. The [full results](FINDINGS.md) separate decision errors from citation penalties.

## Run a new investigation

```sh
python3 -m witness.host start pilot/state pilot/desk --trial w01
```

Give the agent only `pilot/desk`. The repository contains the answer keys. Run `python3 -m witness.host advance pilot/state` once after each filing, keeping the same agent across all three deadlines. The [protocol](PROTOCOL.md) includes the exact prompts and instructions for the two single-submission tasks.

Run the tests with `python3 -m unittest discover -s witness -t .`.
