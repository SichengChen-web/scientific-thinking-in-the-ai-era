# Knowledge navigator for research methods

*Design note — not implemented or user-tested.*

My own experience learning statistics suggests that getting explanations is rarely the only difficulty. Understanding the connection between an abstract method and a scientific problem can take much longer.

Imagine a researcher opening a statistical analysis step and selecting “I don't understand this method”. Instead of receiving another long explanation, they see a small map of the prerequisites, how they connect, and which concepts matter to this particular analysis. They can expand each node to see a numerical example and its scientific interpretation.

The researcher could then explain the method without assistance, try a new example and identify a failure case. Feedback should address the missing reasoning rather than simply reveal the answer. A model-generated quiz is itself fallible, so important checks should have reliable reference solutions or independent review.

A first version could focus on LDA with a fixed set of worked examples and exercises. It should allow experienced users to skip the learning path. The goal is to help people decide how much they understand, not to force everyone through a test.

Possible measures: time to complete an unfamiliar task, unaided explanation quality, performance on a new problem, and ability to identify inappropriate method use. Compare these against ordinary chat-based assistance. Test whether the extra learning step is worth the time.

This is a hypothesis from my own experience, not a validated claim about other researchers or a feature-gap assessment of an existing product.
