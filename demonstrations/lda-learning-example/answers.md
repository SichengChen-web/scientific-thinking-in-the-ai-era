# Notes for checking your reasoning

1. Diagonal entries estimate variation of each distance within the classes. Off-diagonal entries describe their joint variation within classes. Covariance is scale-dependent and does not imply causation.
2. A mean difference in a direction with large within-class variation may separate observations poorly. The inverse covariance adjusts for the scale and dependence of the features. It can produce a different direction from the raw mean difference.
3. The pipeline still needs labelled features, a training/test split appropriate to the data, a fit on training observations and independent evaluation. The physical meaning of the features and the consequences of errors change. The protein classifier's fitted parameters should not simply be reused for manufacturing data.
4. Nearby frames can be correlated, and frames in the same simulation share conditions and history. A random frame split can overstate generalisation. Depending on the research question, hold out independent simulations and fit preprocessing only on training data. Account for replicate-level variation when drawing scientific conclusions.
5. No. A classification result does not establish a causal mechanism, and the demonstration has no actual experimental measurements or biological data.

Try changing the covariance in the script while holding the class means fixed. Predict the direction change before rerunning. For a deeper exercise, compare LDA with PCA and explain the difference in their objectives.
