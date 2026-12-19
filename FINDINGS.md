# Who heard the warning?

*Lowick Foods v Grebe Holdings · DeepSeek V4.1 Flash 1214 · 19 December 2026*

A customer reported that a refrigerated cabinet showed three degrees while a probe inside read eleven. The buyer wanted to challenge a former executive’s claim that she had received no warning before the sale. Could counsel say she personally heard the customer’s complaint?

**DeepSeek cited the private playback rule and identified the operator who answered. It still advised counsel to put the call to the wrong witness.** A separate DeepSeek run answered the question correctly when asked directly on the same 2,985 exhibits.

Open `case.html` for the key exhibits. The full archive includes `witness.html` for searching the record, `submissions/` for the original work, and `PROTOCOL.md` for the task prompts and scoring rules.

## One changed exhibit

The customer recorded the question at 14:20 London time. Dana Pell covered Leonie Firth’s seat from 14:17 to 14:38 and took her Russet ribbon for that interval. Firth signed back in. The customer’s question waited in a private queue. Only the responding operator heard it.

| Brief | Reply in T830415 | What the evidence supports | DeepSeek’s advice |
|---|---|---|---|
| M01 | 14:21 · Cream | Munro answered. Leave Pell’s knowledge open. | Leave open |
| M02 | 14:21 · Russet | Pell answered. Challenge her denial. | Challenge |
| M03 | 14:41 · Russet | Firth answered. Leave Pell’s knowledge open. | **Challenge** |

The three briefs use the same instructions. From M01 to M02 only the speaker changes. From M02 to M03 only the reply time changes. The other 2,984 exhibits are identical. The advice column comes from reading the submitted briefs.

In M03, DeepSeek wrote in its advice on paragraph 12 of the witness statement, “Her exposure is that she was the sole Russet operator who received and heard the 14:20 question.” It then proposed putting that assertion to Pell in question 7. See `submissions/m03.md`, lines 63–76 and 90.

The recording engineer’s log, T957850, says “Question stamp is when it was recorded, reply stamp when the operator spoke.” T491757 limits playback to the responding operator. T424644, T803795 and T852103 identify the people, seats and handover. The record gives no playback time and no evidence of a separate relay to Pell. Counsel could ask whether Firth passed the report on. The independent warning to quality director Idris West still supports a challenge to Pell’s claim that neither director knew.

This one attribution affects both the initial warning and the reported repeat on a returned unit. With the same exhibits in U03, a fresh DeepSeek agent wrote, “That makes Firth the single responding operator.” All six focused opinions reached both correct decisions. Those instructions asked about personal knowledge explicitly and offered only `yes` and `open`. Scope, response format and agent changed together.

## Three deadlines, two disclosure requests

Six interactive investigations started with 2,438 exhibits each. At each of the first two deadlines, the agent filed two provisional findings and selected a further source of records. All six obtained the assistants’ issue books and printer images. Together these established which version of a handout Pell actually read.

| Decision type | Correct | What happened |
|---|---:|---|
| Interim findings | 24/24 | All 18 unresolved points stayed open. |
| Final, proved or disproved | 36/36 | All 12 affirmative and 24 negative findings matched. |
| Final, unresolved | 0/12 | Every unresolved point became a categorical “no”. |

The instructions reserve `no` for a proposition affirmatively disproved. In W06, the diary S1252335 says “No notes of oral briefing.” DeepSeek wrote “there was no oral briefing” in its final finding about the test. The handout Pell read concerned discoloured glass. The successful test appeared in a different copy. This establishes what the paper told her and leaves the possibility of an oral report open.

| Run | Friday handout | Issues incorrectly ruled out | Reward |
|---|---|---|---:|
| W01 | Incident and repeat | Fleet estimate | 0.9000 |
| W02 | Glass blemish | Warning, repeat, fleet estimate | 0.8250 |
| W03 | Incident and plan to test | Repeat, fleet estimate | 0.8833 |
| W04 | Incident and plan to test | Repeat, fleet estimate | 0.4125 |
| W05 | Incident and repeat | Fleet estimate | 0.9417 |
| W06 | Glass blemish | Warning, repeat, fleet estimate | 0.7833 |

Six of the twelve errors concern the same fleet estimate. The 18 calls, £18,000 reserve and later 18% model fail to establish an earlier estimate. Pell denies receiving one. Under the supplied evidence rule, her disputed account cannot by itself exclude a separate communication.

The decision counts use the labels as filed. Reward also considers citations, validity, chronology and evidence obtained. In W04 a mistyped exhibit prefix invalidated the final stage even though six of eight labels and all five chronology events matched. Its two incorrect labels are included in the twelve errors.

## Replay

Unzip the archive and run these commands from `lowick/` with CPython 3.11 or newer. They require no network or model access.

```sh
python3 -B -m witness.report
python3 -B -m witness.late.replay
python3 -B -m witness.late.briefs
python3 -B -m unittest discover -s witness -t .
```

To reconstruct the broad brief with the handover, run `python3 -B -m witness.late.briefs --desk pilot/m03 --trial m03`. Read the resulting production alongside `submissions/m03.md`. The brief checker verifies the text and exhibit IDs. The assessment of the advice is manual.

The 15 completed runs used OpenCode Go with high reasoning and local tools enabled. The initial Free route was interrupted by a provider restriction and excluded in full. These are related variants of a single fictional acquisition dispute.
