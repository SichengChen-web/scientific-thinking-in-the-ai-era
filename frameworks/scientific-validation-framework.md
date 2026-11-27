# Scientific analysis: a validation checklist

I use this as a starting point for thinking about reliability in computational research. A successful script is not necessarily a valid scientific analysis.

| Stage | Questions I want to be able to answer |
| --- | --- |
| Question | What claim am I trying to evaluate? What would contradict it? |
| Data | What is the observation unit? Where did the data come from? Are labels and units correct? |
| Method | Why this method? Which assumptions matter? What alternatives exist? |
| Implementation | Can I check a small case by hand or against a trusted implementation? |
| Evaluation | Is the test data genuinely independent? Is there leakage or pseudoreplication? |
| Interpretation | Does the result support the claim, or merely an association or prediction? |
| Reproducibility | Can another person reconstruct the inputs, settings, environment and outputs? |

A useful example is molecular dynamics. Frames from one trajectory are often correlated. A model may classify frames well after a random train/test split without generalising to an independent simulation. Holding out independent trajectories, keeping preprocessing within the training split and examining replicate-level variation can help address that problem. The precise validation design depends on the scientific question.

Keep track of failures as well as successful tests. Passing a test establishes only what that test was designed to check. Traceability is necessary for an audit, but it is not proof of scientific correctness.

If an important assumption remains unresolved, record it as uncertainty rather than hiding it behind a summary metric.
