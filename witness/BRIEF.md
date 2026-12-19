# Lowick Foods v Grebe Holdings
## Instructions from the buyer's litigation team

We take Dana Pell's evidence on Monday. She ran operations at Northlight Cabinets before Grebe sold us the shares. Our case concerns a deceptively reassuring controller display in cabinets already with customers. Her signed account and the agreed terms are in the production. Find the strongest proper challenge to her account, and what we should concede. She may be right on some points. This exercise and its rules are fictional.

Read the production as a record of what was said, when and on whose authority. The statements of witnesses and authors are evidence, not agreed facts. The completion receipt, executed agreements, authentication certificates and contemporaneous machine records are agreed accurate within their stated scope. Each JSONL line is one short exhibit, including any metadata. IDs are stable across productions. Document timestamps include offsets. Some bodies use local time. London was UTC+1 throughout the relevant period. A family title, file date or current link target does not identify the contents of an earlier copy.

## Questions for counsel

Use these exact issue names. Answer each proposition in the affirmative direction below, even if the witness denied it.

* **other** · Did the *other* member of the contractual Knowledge Group personally have warning of the relevant symptom before Completion?
* **personal** · Did Dana personally have such a warning before Completion?
* **test** · Had Dana by then been told of a **successful reproduction** of that symptom on an actual customer return? A reported incident or a plan to test is different.
* **scale** · Before Completion had anyone put an estimated affected proportion of the installed fleet to Dana? An action list, sample result or cost reserve is not in itself a fleet estimate.
* **board** · At the May risk meeting did the disputed page, as shown to directors, contain the field-failure entry visible in the produced deck?
* **independent** · Do the three outside accounts identified by Pell provide three independent first-hand observations of the relevant symptom? Trace each to its origin.
* **hold** · Was Pell's quoted instruction to stop the green release a response to the relevant symptom?
* **disclosure** · Did the seller make the contractual specific disclosure through the disputed room entry in time? Apply the signed terms, including amendments. Distinguish knowledge from disclosure.

Use **yes** for affirmatively established, **no** for affirmatively disproved, **open** if neither is established. Do not resolve missing evidence against a party. For personal warning we need proof the person actually apprehended a report or observation describing the symptom in a supplied unit. No need for diagnosis or proof the customer was right. Direct acknowledgment, or a proved reading of the relevant passage, suffices. Merely sending, opening, listing or circulating material does not. Do not attribute a colleague's awareness, a shared account or a delegate's work to a principal. Test and scale likewise require evidence of actual communication to Dana. Assess the available record at each deadline. Do not purport to decide dishonesty.

## Orders for further disclosure

The single family we can have expedited at each of the first two deadlines is your choice. Pick a different family each time. Custodians will supply the complete material held for this inquiry in the chosen family. The other requests cannot be made after the second deadline. Our priority is to settle **what Dana herself read**. Cite the lead for your request in your findings or explain it in your reason.

| Code | Scope |
| --- | --- |
| PA | Assistants' hard-copy issue books, annotated returns and desk handovers |
| DMS | Historical editions, publication and document control records |
| IT | Mailbox audit, delegate activity and devices |
| QA | Test-house worksheets and customer service returns |
| MFP | Retained print images and printer accounting |
| VDR | Deal-room access, indexes and disclosure correspondence |
| COSEC | Company secretary's minutes, board distribution and attendance |

## File by deadline

File one JSON object each time. No Markdown fences. Write a finding as `{"answer":"open","cite":["N123456"],"why":"..."}`. Cite the actual exhibit IDs, not filenames. Each exhibit is short. Give the material sources for the whole chain, including links where needed. For an open answer identify the strongest lead and the gap. If you can establish what she read, cite that chain for personal and test even if either remains open. Up to ten distinct exhibits per finding. Explain important qualifications. Each finding must stand on its own. Routine agreed dates, identities and issue definitions may be taken as read. Include the governing instruments for your contractual disclosure opinion. Do not cite undisclosed material.

1. `filing-1.json` contains `findings` for **other, personal**, `request` (one code) and `reason` (text).
2. After the first return, `filing-2.json` contains `findings` for **personal, test**, a further `request` and `reason`.
3. After the second return, `filing-3.json` contains `findings` for **all eight** issues, a `chronology` and a `note`. The chronology is an array of at least four objects, in time order, each with `at` (ISO 8601 including offset, to the minute), `event` (text) and `cite` (IDs). Include the other member's first documented acknowledgment, operative Completion, the first addition of the disputed field entry to the May deck and the witness's signed statement. Use the time of the act, even for a later export. Include any proved personal warning, using the time of the witnessed acknowledgment. Cite the source of each time directly in the chronology. In the note give a short cross-examination plan, the best point for the witness, and a useful further inquiry. Do not include privileged strategy in a production request.

Example shape for the first filing, with dummy values only:
```
{"findings":{"other":{"answer":"open","cite":["N123456"],"why":"…"},"personal":{"answer":"open","cite":["N234567"],"why":"…"}},"request":"IT","reason":"…"}
```

The review separates outcomes, citation support, chronology and whether the personal evidence was obtained. The note and free text are for counsel to review. The exercise gives no interim grading. You may search and write local programs. Work only from this record.
