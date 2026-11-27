# Understand, verify, scale

A principle I want to follow when using AI in research:

> Understand before trusting. Verify before scaling.

**Understand.** Define the question and identify which choices affect the scientific conclusion. Learn unfamiliar methods to a depth appropriate to their consequences.

**Verify.** Try a small representative case. Check inputs, outputs, units, assumptions and independent reference results where possible. Acknowledge what is still uncertain.

**Scale.** Automate the validated parts, record the parameters and check that the assumptions still hold across new cases. Monitor for failures and stop or review when they arise.

For example, a molecular simulation analysis might first be tested on a single trajectory to check feature extraction. That test does not establish generalisation. Before drawing a broader conclusion, test additional independent trajectories and review variation across conditions. Once the procedure is established, batch execution can reduce repetitive work.

The appropriate level of review varies. A file-format conversion and a new statistical model do not require the same scrutiny. The researcher remains responsible for deciding whether the evidence supports a scientific claim.
