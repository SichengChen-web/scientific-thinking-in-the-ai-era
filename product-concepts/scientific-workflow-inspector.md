# Scientific workflow inspector

*Design note — not implemented or user-tested.*

A chat history is not a particularly convenient way of checking everything that has happened in a long computational project. Analyses have dependencies: an upstream change can invalidate downstream figures, and I may need to revisit the reason for a choice made weeks earlier.

I would like to explore a visual interface that makes an analysis easier to inspect, rather than just producing a final report.

```mermaid
flowchart TD
    A[Input data] --> B[Quality control]
    B --> C[Feature extraction]
    C --> D[Statistical analysis]
    D --> E[Validation]
    E --> F[Interpretation]
    E -->|Revise method| D
```

Each step would show its inputs, method and rationale, actual executed code, parameters, output, validation status and dependencies. A change to an upstream input would mark downstream outputs as needing review or recomputation. A method I do not understand would link to the [knowledge navigator](knowledge-navigator.md).

An initial prototype could operate on a small synthetic dataset with a manually defined workflow. It would not need to run arbitrary code or access private lab data. The first question is whether researchers can inspect the work more effectively, not whether a fully autonomous agent can be built.

One possible evaluation: give participants a workflow with a deliberately introduced mistake and compare time and accuracy of detection against a conventional text report. Track false alarms and review effort, too. No improvement is claimed until tested.

Open question: does this provide enough information to review a decision without overwhelming the user? Transparency alone does not make an unfamiliar method correct.
