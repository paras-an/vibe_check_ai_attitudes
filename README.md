# Vibe Check | Can AI attitudes give away your age?

Younger adults reported greater AI awareness in all 24 countries studied. Yet a model using AI attitudes alone identified just 118 of 1,210 young adults in the test set.

**Analysis by** John Champion, Paras Yadav, Samuel Djanogly and Shaohui Fu  
**Dashboard by Paras Yadav**

[Open dashboard](https://paras-an.github.io/vibe_check_ai_attitudes/) · [Read the PDF](docs/Vibe_Check_Report.pdf) · [Aggregate results](docs/results.json) · [Method and checks](docs/method.md)

**Analysis and tools** · Python with pandas, NumPy, scikit-learn and Matplotlib for survey analysis, modelling and visualisation.

**Interactive dashboard** · HTML for structure, CSS for layout and styling, and JavaScript for charts and filters.

![Vibe Check country comparison and prediction results](docs/preview.png)

## The question

Can a difference between age groups help predict the age of one person? We studied 28,333 adults, comparing what people had heard about AI, how they felt about it and whom they trusted to regulate it.

## What we found

* **Awareness.** The average difference between adults aged 18 to 29 and those aged 50 or older was 30.7 percentage points. Adjusting for education reduced it to 29.5 points.
* **Optimism.** In 23 countries, younger adults were more likely to say they felt more excited than concerned. The gap excluded zero in 19. Indonesia had a reversed estimate with an interval spanning zero.
* **Age prediction.** Balanced accuracy was 0.395 for attitudes, 0.435 for country and 0.476 for both. A majority prediction scored 0.333.
* **Concern.** The full model achieved 0.680 test AUC, 64% recall and 48% precision.
* **Trust.** The trusting profile included 34% of young adults and 21% of older adults. The four profiles overlap.

## How we checked the analysis

Survey weights reproduced all 48 country and question distributions after rounding. Only one matched without weights. National education scales needed a common coding scheme. We compared alternatives and checked whether the gaps changed.

We used Python, pandas and scikit-learn, bootstrap intervals, held-out test sets and clustering. Group differences cannot establish a causal effect of age. Prediction quality varied by country.

## Run it

Download and open `docs/index.html` in a browser. The dashboard works offline. Select a country, switch between awareness and optimism, or compare the trust profiles.

To rebuild, follow the [data and notebook guide](docs/method.md). The dashboard and export script were added after the original project.

## Source

[Spring 2025 Survey Data](https://www.pewresearch.org/global/dataset/spring-2025-survey-data/). Pew Research Center, Washington, D.C. [Terms of use](https://www.pewresearch.org/about/terms-and-conditions/).

Pew Research Center bears no responsibility for the analyses or interpretations of the data presented here. The opinions expressed herein, including any implications for policy, are those of the author and not of Pew Research Center.
