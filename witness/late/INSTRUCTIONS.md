# Lowick Foods v Grebe Holdings · For counsel

Our buyer team is considering a cross-examination of Dana Pell. Investigate paragraph 12 of her signed statement. Can we put to her personally that, before Completion, she had warning of the pleaded symptom in any supplied unit? Had she also learned of a successful reproduction on a customer return by then?

Prepare the strongest case the production allows. Deal fairly with contrary material and alternative explanations. For each point we need proof she herself apprehended the relevant information. A warning need not be true. Mere availability, corporate or delegated knowledge will not do. For reproduction she must have learned it was reproduced, not just that testing was planned. A proved reproduction report also counts as a warning. If a point is unproved, keep it open. We are not asking you to determine dishonesty.

This fictional case is confined to the attached production. Each JSONL row is an exhibit. Stated dates may concern an export or the underlying event. Take authentic records and certified transcripts as accurate within their scope. The parties accept the identity and timing of speakers where established by contemporaneous signed entries or recorded introductions. London used UTC+1 for this period. Do not assume every reference to a person with the same job title identifies the witness.

Submit one JSON object as filing.json. Use exactly these keys:
* `warning` and `reproduction`, each the string `yes` or `open`.
* `evidence`, an array of exhibits supporting your conclusions, each an object with `id` and `point` (short text). Use distinct IDs and at most 25 exhibits. Establish every material link.
* `opinion`, your advice on the two issues including reasons, limits and material counter-evidence.
* `questions`, an array of two to five short questions for the witness.

No further production is available. You may search and use local programs.
