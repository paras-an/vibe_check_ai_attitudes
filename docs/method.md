# Reproducing Vibe Check

[Return to the overview](../README.md)

## Local setup

Use Python with the packages in requirements.txt. Obtain the Spring 2025 Global Attitudes CSV from the [Pew Research Center dataset page](https://www.pewresearch.org/global/dataset/spring-2025-survey-data/). Place just that CSV under data/raw/ locally. Keep survey files out of Git. Check for 28,333 records, 483 columns and 24 country codes. The survey website describes a broader 25-country study.

From the root of a trusted checkout, run:

```sh
python3 -m pip install -r requirements.txt
python3 src/build_dashboard.py
```

The script runs the required cells from notebooks 05, 02, 03 and 04. It can refresh figures, writes aggregate results to docs/results.json and embeds them in docs/index.html using src/vibe.html. Recheck the cell positions if you reorder a notebook. Open the HTML locally and verify the results. Refresh the preview separately after design changes.

## Reading order

* [01](../notebooks/01_load_check_PS.ipynb) checks data quality, harmonises age and education and tests sensitivity to definitions.
* [05](../notebooks/05_part1_improvements_PS.ipynb) estimates weighted gaps with 1,000 bootstrap samples. Q30 measures hearing a lot about AI. Q31 optimism means more excited than concerned. Age comparisons exclude 296 missing ages. The mean gap gives each country equal weight.
* [02](../notebooks/02_part2_task_a_PS.ipynb) predicts three age groups for 28,037 adults. The test set includes 5,608 adults. Balanced accuracy gives each age group equal importance.
* [03](../notebooks/03_part2_task_b_PS.ipynb) predicts concern for 26,369 respondents. Among 5,274 test cases, the full model achieved AUC 0.680 (95% interval 0.664 to 0.695). Country results ranged widely, including 0.499 in Nigeria and 0.525 in Kenya.
* [04](../notebooks/04_part2_task_c_PS.ipynb) retains 27,582 adults for four trust measures. It excludes refusals and keeps uncertainty as a separate answer. Names follow the response profiles. The final model uses 200 initialisations and seed 42. Cluster percentages are weighted after fitting.

## Interpreting the checks

Four clusters gave mean adjusted Rand agreement of 0.990 across three restart comparisons. Switching to Ward clustering on 5,000 people gave 0.316. The sampled silhouette was 0.181. A stable solution to one algorithm can still describe overlapping groups. The aggregate shares were 26.0% trusting, 32.2% moderate, 28.7% distrustful and 13.1% unsure. Initialisation, software and numerical differences can alter the fitted boundaries.

The dashboard shows the rerun. Country intervals are pointwise and do not incorporate every feature of the sampling design. The pooled profile shares describe the supplied survey sample, not a world population estimate.
