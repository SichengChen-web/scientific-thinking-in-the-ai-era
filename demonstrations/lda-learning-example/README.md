# Learning LDA through two problems

This is a teaching example, not a molecular dynamics study. All data are generated in the script. Each row is an independent synthetic observation, not a frame from a trajectory.

## Question

Suppose two conditions produce different distributions of two hypothetical protein distances. Can a linear combination of the distances separate the conditions on independent observations?

LDA uses class means and within-class covariance to find a discriminant direction. In the two-class, shared-covariance case, that direction is proportional to the inverse of the pooled covariance matrix times the difference in class means. It is not simply the direction of greatest total variance (the objective of PCA).

Here the two features are measured in arbitrary distance units, and labels are known. The synthetic classes have the same population covariance. Real simulation data may not meet these assumptions.

## Run

From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python lda_demo.py
python -m unittest test_lda_demo.py
```

The script prints the estimated training class means, pooled covariance, discriminant direction and held-out accuracy. It also applies the same modelling procedure (refitting from scratch) to a separate synthetic manufacturing example. No preprocessing is fitted on test observations.

## Try before looking at the solutions

1. What does the diagonal of the covariance matrix mean in the protein example? What does an off-diagonal entry mean?
2. Why might covariance alter the LDA direction compared with the difference of class means?
3. Explain how you would use the same procedure to classify manufactured parts by two measurements. Which parts of the method stay the same? Which interpretations change?
4. If observations were instead frames from a small number of MD simulations, why would a random frame-level split be problematic?
5. Does good held-out classification establish a causal mechanism?

[Notes for checking your reasoning](answers.md)

This example deliberately leaves out real MD trajectory processing, correlated samples, model selection and biological inference. It is a small exercise in method understanding and transfer, not a validated scientific pipeline.
