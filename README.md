# CSPC - Computer Science for Physics and Chemistry
My coursework repository. Each practical is under PW<n>/Lab <X>/.

## Setup
Create the environment for a given lab:
conda env create -f PW<n>/Lab\ <X>/environment.yml
conda activate cspc

---

## PW1 - Lab A: Reproducible Foundations
**What I built:**
- Two tests (test_rejects_negative_rate(), test_matches_law()) using pytest to check error raising and simulation correctness.
- Speed test in speed.py using time.pref_counter() to track and compare execution time of loop and numpy vetsions of decay.

**Speed comparison (loop vs NumPy):**
- loop : 3.4080823150000015 s
- numpy : 0.024006272999940848 s
- speed-up: 141.966323344252 x faster

**Tests:** all passing?
yes

**Conclusion:**
- All tests were passed and speed was calculated for two decay functions. I noticed that numpy is much more faster than simple loop because of the implementing function on whole array (vectorize) rather than iterating through each element in the loop, which makes it more effective to use for difficult calculations. Speed test may vary due to the laptop and OS condition in each moment.
- My repository was tested by my groupmate. All tests were passed, speed test was run.

## PW1 - Lab B: Data, Plotting and Automation
**What I built:**
- Program to plot two figures and save them as a .png file for using matplotlib and numpy.
- Add simple automation script for Snakefile

**Showed Data**
- 2 figures with shared x and y axes.
- 1st figure is scatter graph with observed results
- 2nd figure is line plot with analicically calculated data
- From the graphs results are almost identical which confirms that law is working.

**Snakefile pipline**
- Snakefile defines input, output and terminal command to automate program execution and reduce unnecessary repetitions if no changes are made.

**Conclusion:**
- By using matplotlib the data can be visualized and studied more comprehensively for patterns, similarities and differences. Automation in this case helps to keep output up to date with the changes process (code, data) and facilitate the work by defining rules and steps of process.

## PW2 - Lab A: Motion from Tracking Data
**What I built:**
- Program to analyse position and time data, find out velocity, acceleration and compare results with average data
- Snakefile for automation of two analysis processes (motion in 1D and 2D)

**Showed Data**
- 3 figures with shared x and y axes.
- 1st figure is line graph position over time, 2nd figure is line graph velosity over time, 3rd figure is line graph acceleration over time
- From the graph the amplification of noise after taking several derivatives is represented.
- 2 figures with path and speed in 2D motion

**Snakefile pipline**
- Targets to get two files by first rule, analyse 1D motion by the second rule, analyse 2D motion by the third rule.

**Conclusion:**
- The second order derivative amplifies the high-frequency measurements noise present in the position data, which create heavy variation in acceleration results.
- Standart deviation is high (28.71612), therefore mean (-8.57968) value is near standart g (-9.81), but not the same.
- When integration is used variation in results supperesed by sumation, so largest difference is just (0.78456)
- In conlusion, diffirentiation amplifies noice in measurements and feel errors, while integration suppress noise.

## PW2 - Lab B: Optimization in Chemistry
**What I built:**
- Program to optimize chemistry datasets via different optimizations techniques such as gradient descent, newton and SLSQP.
- Snakefile for automation of two analysis processes (kinetics and titration)

**Showed Data**
- Comparasion of 3 optimization techniques on simple and complex functions with different starting point.
- Curve-fitting optimization for a reaction rate (rate constant) with minimization of total error
- Optimization of equilibrium constant by minimizing amount of matter
- Titration equivalence point optimized by gradient.

**Snakefile pipline**
- Targets to get two files by first rule, analyse kinetics.csv by the second rule, analyse titration.csv by the third rule.

**Conclusion:**
- All techniques agree (3.00) on simple functions with one minimum point. When function becomes more complex with several min/max points methods give different results.
- x0=0: Gradient descent = SLSQP = -1.3, Newton=0.17.
- x0=2: Gradient descent = Newton = 1.13, SLSQP=-1.3
- Newton method can show minimum when d2f > 0 (-5.65, x0=0) and maximum when 2df < 0 (9.35, x0=2) depending on starting point
- If function has several stationary points, Newton method goes until the nearest to the initial x0. It is due to the dg=0 which is used in this method. In Gradient descent slope going downwards, so the second starting point leads to the nearest minimum (it doesnt go upwards if needed).
- In kinetics k=0.26 which is fitted rate constant and optimized by curve-fitting, where squared error between measurement and theoretical value is minimized.
- Equilibrium point is optimized (x=0.66) and amounts are calculated(I2=0.34, H2=0.34, HI=1.33), by highliting eq. point.
- Equilibrium point is computed by taking largest gradient (50.0 ml) and pH jump is plotted.

## PW3 - Lab A: Data, Distribution, Testing, and Causation
**What I built:**
- Program to identify distribution of data in dataset.
- Snakefile for automation of figures generation from analysed data.

**Showed Data**
- Age is distributed approximatelly normally with more values on the left side (age < 70)
- Chortesol is skewed to the right (skew < 0, mean > median), there exist a standalone value. (W = 0.95; p = 5.91e-09)
- Resting blood pressure is skewed to the right (skew > 0, mean > median)
- Max heart rate is skewed to the left (skew < 0, mean < median)
- Q-Q ploting and p-value for resting blood pressure and max heart beat are varied noticingly from normal distribution. In age and cholesterol Q-Q plot approximatelly fit the normal distribution (minor head/tail differences) while p-value ensures it is not normal.

**After statistical check**
- After computation by Shapiro method all 4 dataframes were defined as not normal.
- Age - W = 0.99; p = 6.07e-03
- Cholisterol - W = 0.95; p = 5.91e-09
- Resting blood pressure - W = 0.97; p = 1.80e-06
- Max heart rate - W = 0.98; p = 7.00e-05

**Snakefile pipline**
- Create distribution.png by the rule

**Conclusion:**
- The shape of heart.csv (Rows & Columns: (303, 14)).
- Distribution of all 4 parameters is not normal according t statistical analysis, even if in histogram it fits quite well.

## PW3 - Lab B: Data, Distribution, Testing, and Causation
**What I built:**
- Continue the program to statistical analysis of heart desease data to investigate correlations.
- Program to analyse a chemical exposure dataset to investivate correlation and causation.
- Snakefile for automation of figures generation from analysed data.

**Showed Data**
- mannwhitneyu() method was selected because all the columns are not distributed normally. U-static=5806.50; p-value=1.86e-13
- By this result thalach (max heart beat) groups (significantly differ), null hypoteses regected.
- Desease: mean=139.26; SE=1.92; CI=[135.43,143.09]
- Healthy: mean=158.38; SE=1.50; CI=[155.38,161.38]
- Indeed 2 groups are different and have a slight diversity in values of mean (se_healthy = 1.5, se_desease = 1.92)
- r=-0.3938, p=1.11e-12. Corilation between age and thalach is negative and moderate relationship.
- Cadmium looks like the cause of cancer because it corelates more (Benzen: r=0.3847, Cadmium: r=0.8800).
- Relationship between pollution index and cancer is strong (r=0.8951, with age r=-0.0338) so we take this colunm to restric two others.
- Real cause is Benzene (corelation after restriction of set by pollution index r=0.6979).
- Entropy of target: 1.00. Meaning that values unpredictible.

**Snakefile pipline**
- Create distribution.png, barchart.png and corilation.png by the rules

**Conclusion:**
- Since values are not normal the selected method is Mann-Whitneyu U test (non-parametric test)
- p-value (1.86e-13) is much smaller than 0.05, so the null hypothesis of no difference between the groups(health and desease) is rejected.
- Patients with heart disease have a lower mean maximum heart rate than healthy individuals in this dataset by statistical test and confidence intervals.
- Age and maximum heart rate have a statistically significant, moderate negative correlation (r=-0.3938). Older individuals tend to have lower maximum heart rates, although age alone does not fully explain the variation in maximum heart rate.
- At fisrt glance causation is determined as Cadmium due to strong correlation (r=0.8800).
- However real causation is determined as benzene. This happens because one feature can correlate better with another in general but not at every individual set. So strong corilation doesnt mean causation.
- Standart restrictions: Benzen: r=0.6979, p=1.15e-30; Cadmium: r=0.3132, p=5.99e-06
- Narrow restrictions: Benzen: r=0.6676, p=1.09e-13; Cadmium: r=-0.0367, p=7.23e-01
- The target variable has high entropy, meaning that its categories are difficult to predict from their overall frequencies alone. However, entropy measures uncertainty in the category distribution; it does not mean that every individual outcome is unpredictable when other features are considered.

## PW4 - Lab A: Concrete Compressive Strength (Supervised Learning)
**Dataset Citation: Yeh, I-Cheng (1998). Concrete Compressive Strength, UCI Machine Learning Repository (ID: 165).**

**What I built:**
- fetch_concrete.py downloads the UCI Concrete Compressive Strength dataset, renames columns, inspects metadata/variables, and saves data/concrete.csv.
- sessionA.py cleans the data, performs linear and polynomial regression, trains KNN and Decision Tree classifiers, evaluates classification metrics and probability thresholds, compares feature importance methods, and tests physics-informed features.
- Plots and tables in results/ (corelation.png, linear_residuals.png, poly_degrees.png, knn_sweep.png, tree_depth.png, feature_importance.png, and A_metrics.csv).

**Showed Data**
- **A1:** cement kg/m^3, slag kg/m^3, ash kg/m^3, water kg/m^3, superplastic kg/m^3, coarse_agg kg/m^3, fine_agg kg/m^3, age day, strength MPa — Target
- **A2:** 25 duplicate rows and 0 missing values (1030 -> 1005 unique rows). df.describe() shows coarse_agg, fine_agg, and cement span hundreds of kg/m^3, whereas superplastic and age span much smaller numerical ranges. strength vs. cement shows a weak-to-moderate positive trend with wide scatter (r = 0.4883); strength vs. age shows a strong non-linear (logarithmic) curve that rises rapidly in early curing days and levels off later (r = 0.3374).
- **A3:** 80/20 split (random_state=42): Training set size: X=(804, 8), y=(804,); Test set size: X=(201, 8), y=(201,).
- **A4:** Equation: y_hat = -23.39_MPa + 0.1167 x_cement_MPa_per_kg + 0.0981 x_slag_MPa_per_kg + 0.0846 x_ash_MPa_per_kg - 0.1314 x_water_MPa_per_kg + 0.3315 x_superplastic_MPa_per_kg + 0.0155 x_coarse_agg_MPa_per_kg + 0.0206 x_fine_agg_MPa_per_kg + 0.1106 x_age_day (intercept in MPa, ingredients in MPa per kg/m^3, age in MPa per day). Plotting test residuals against log(age) shows residuals concentrated on the positive side at intermediate ages and negative at extremes rather than randomly scattered around zero.

| Metric | Value |
| :--- | :---: |
| Train RMSE | 10.002 MPa |
| Test RMSE | 11.191 MPa |
| Test MAE | 8.895 MPa |
| Train R2 | 0.610 |
| Train Adj R2 | 0.606 |
| Test R2 | 0.580 |

- **A5:** Polynomial Regression Comparison (at degree 4, features expand to p = 494, more than half of n = 804 training rows, causing test R^2 to become strongly negative and test RMSE to spike while training R^2 adjusted remains high):

| degree | p | train_RMSE | test_RMSE | test_MAE | train_R2 | train_adj_R2 | test_R2 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 8 | 10.002 | 11.191 | 8.895 | 0.610 | 0.606 | 0.580 |
| 2 | 44 | 6.989 | 8.308 | 6.220 | 0.809 | 0.798 | 0.769 |
| 3 | 164 | 4.396 | 5.952 | 4.501 | 0.925 | 0.905 | 0.881 |
| 4 | 494 | 2.334 | 39.410 | 10.028 | 0.979 | 0.945 | -4.206 |

- **A6:** Class proportions: 0 (< 40 MPa) = 0.6418 (64.2%), 1 (>= 40 MPa) = 0.3582 (35.8%). Chosen K = 7; Test accuracy with StandardScaler: 0.8358; without StandardScaler: 0.8209. 5-split test accuracies (random_state 0..4): [0.801, 0.8507, 0.8209, 0.8358, 0.806] (Mean: 0.8229 | Std: 0.0185 | Range: 0.0498).

| K | train_acc | test_acc |
| :---: | :---: | :---: |
| 1 | 0.997512 | 0.830846 |
| 3 | 0.934080 | 0.800995 |
| 5 | 0.906716 | 0.815920 |
| 7 | 0.893035 | 0.835821 |
| 15 | 0.848259 | 0.825871 |
| 25 | 0.840796 | 0.805970 |
| 51 | 0.804726 | 0.781095 |
| 101 | 0.757463 | 0.736318 |

- Decision Tree (tree_depth.png) — Top two levels (max_depth=4): Age is checked at 42 days, then cement on 257.7 then water on 156.2 (if cement > 257.7 then superplastic at 0.95); if age > 42, superplastic is checked on 6.45 then fine_agg on 749.55 (if superplastic > 6.45 then cement on 203.35).

| max_depth | n_leaves | train_accs | test_accs | gap |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 2 | 0.7550 | 0.7015 | 0.0535 |
| 2 | 4 | 0.7550 | 0.7015 | 0.0535 |
| 3 | 8 | 0.8396 | 0.7960 | 0.0435 |
| 4 | 16 | 0.8694 | 0.8259 | 0.0435 |
| 5 | 26 | 0.8893 | 0.8458 | 0.0435 |
| 6 | 38 | 0.9303 | 0.8408 | 0.0896 |
| 8 | 61 | 0.9726 | 0.8557 | 0.1169 |
| None | 80 | 0.9975 | 0.8806 | 0.1169 |

- **A7:** Classification Metrics & Threshold Change for KNN (K=7):

| model | TP | FP | FN | TN | accuracy | precision | recall | f1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| KNN (K=7) | 54 | 15 | 18 | 114 | 0.8358 | 0.7826 | 0.7500 | 0.7660 |
| Decision Tree (max_depth=4) | 58 | 21 | 14 | 108 | 0.8259 | 0.7342 | 0.8056 | 0.7682 |

| threshold | TP | FP | FN | TN | precision | recall |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.3 | 61 | 23 | 11 | 106 | 0.7262 | 0.8472 |
| 0.5 | 54 | 15 | 18 | 114 | 0.7826 | 0.7500 |
| 0.7 | 39 | 11 | 33 | 118 | 0.7800 | 0.5417 |
| 0.9 | 18 | 1 | 54 | 128 | 0.9474 | 0.2500 |

- **A8:** Feature Importance Comparison (raw coefficients differ in ranking from standardized coefficients due to differing measurement units, while standardized coefficients, tree importances, and permutation importances all rank cement and age among the top drivers, with slag ranking 2nd in standardized linear coefficients, and superplastic ranking 3rd in tree and permutation importances while water has a negative linear effect and smaller tree/permutation scores):

| feature | raw_coef | std_coef | tree_imp | perm_knn_f1 | perm_knn_std | perm_tree_f1 | perm_tree_std |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| cement | 0.1167 | 12.1188 | 0.2895 | 0.1646 | 0.0359 | 0.1932 | 0.0310 |
| slag | 0.0981 | 8.4373 | 0.0199 | 0.0552 | 0.0208 | 0.0000 | 0.0000 |
| ash | 0.0846 | 5.4395 | 0.0000 | 0.0159 | 0.0160 | 0.0000 | 0.0000 |
| water | -0.1314 | -2.8279 | 0.0371 | 0.0680 | 0.0247 | 0.0098 | 0.0105 |
| superplastic | 0.3315 | 1.9708 | 0.1929 | 0.0663 | 0.0316 | 0.1706 | 0.0289 |
| coarse_agg | 0.0155 | 1.1990 | 0.0080 | 0.0384 | 0.0178 | 0.0000 | 0.0000 |
| fine_agg | 0.0206 | 1.6699 | 0.0861 | 0.0808 | 0.0250 | 0.0663 | 0.0176 |
| age | 0.1106 | 6.8945 | 0.3666 | 0.1757 | 0.0335 | 0.1338 | 0.0304 |

- **Bonus:** Physics-Informed Features (replacing age with ln(age) and water with w/b = water/(cement + slag + ash) keeps p = 8 features while raising test R^2 well above plain linear regression):

| model | p | test_R2 |
| :--- | :---: | :---: |
| Linear + log(age) | 8 | 0.804 |
| Linear + log(age) + w/b | 8 | 0.806 |

**Conclusion**
- Duplicate rows must be removed before splitting so identical examples do not leak across train and test sets and artificially increase performance. Large scale differences across features make StandardScaler essential for distance-based models like KNN and polynomial numerical stability.
- The systematic curved pattern in linear residuals confirms a non-linear relationship, meaning plain linear regression underfits. Degree 3 polynomial regression is optimal because it minimizes test error and the train–test gap. Degree 4 severely overfits because p = 494 approaches n = 804, and training R^2 (adjusted) fails to warn against this because it is computed only on training data.
- K = 7 balances bias and variance in KNN, while max_depth = 4 for the Decision Tree avoids the overfitting of an unpruned tree (None) and keeps the rules human-readable. The top tree splits on age, cement, and water align with concrete curing physics.
- On a construction site, a False Positive (FP) is the dangerous mistake because weak concrete (< 40 MPa) would be approved for structural use; precision controls it. Raising the decision threshold to 0.7 (or 0.9) reduces FP and increases precision, at the cost of lower recall (more False Negatives, meaning some acceptable concrete are rejected or require further testing).
- All importance methods agree that age, cement, and water drive predictions, matching engineering principles, though high statistical importance alone does not establish causation without controlled experiments. Encoding domain physics ln(age) and w/b ratio achieves high accuracy with only p = 8 features, proving that physical insight can outperform blind high-degree polynomial complexity.

## PW4 - Lab B: Wine Chemistry (Unsupervised Learning & Snakemake Automation)
**Dataset Citation: Forina, M., et al. "Wine Recognition Data", UCI Machine Learning Repository (loaded via sklearn.datasets.load_wine).**

**What I built:**
- sessionB.py to explore the 178-wine chemical dataset without labels, compare raw vs. standardised PCA, select k for K-Means via the elbow curve, inspect cluster centres in real units, evaluate clustering agreement against true cultivars, and compare unsupervised agreement with supervised KNN.
- Snakefile to automate the full PW4 workflow so a single command reproduces all datasets, tables, and figures.
- Plots and tables saved in results/ (B_agreement.csv and Session B PCA/elbow/cluster figures).

**Showed Data**
- **B1. Dataset & Numerical Scales:** Chemical analysis of 178 wines grown in the same region of Italy from 3 different cultivars, measured across 13 continuous chemical features. X.describe() shows the largest numerical ranges and standard deviations are proline (278-1680, SD 314.9) and magnesium (70-162, SD 14.28), while the smallest are nonflavanoid_phenols (0.13-0.66, SD 0.124) and hue (0.48-1.71, SD 0.229).
- **B2. PCA on Raw Data:** On unscaled data, PC1 captures 99.81% (0.9981) of total variance, with a loading of 0.9998 on proline alone because proline has the largest numerical scale and variance (99,166).
- **B3. Standardised PCA:** 8 components are needed to retain at least 90% of the total variance (92.02%), while the PC1–PC2 plane captures 55.41% (36.20% + 19.21%). PC1 is driven positively by flavanoids (+0.423), total_phenols (+0.395), od280/od315 (+0.376), proanthocyanins (+0.313), and hue (+0.297), and negatively by nonflavanoid_phenols (-0.299), malic_acid (-0.245), and alcalinity_of_ash (-0.239). PC2 is driven positively by color_intensity (+0.530), alcohol (+0.484), proline (+0.365), ash (+0.316), and magnesium (+0.300), and negatively by hue (-0.279) and od280/od315 (-0.164). Scattering on the PC1–PC2 plane shows 3 visual groups arranged in a U shape.

| PC | explained_variance_ratio | cumulative_variance |
| :---: | :---: | :---: |
| PC1 | 0.3620 | 0.3620 |
| PC2 | 0.1921 | 0.5541 |
| PC3 | 0.1112 | 0.6653 |
| PC4 | 0.0707 | 0.7360 |
| PC5 | 0.0656 | 0.8016 |
| PC6 | 0.0494 | 0.8510 |
| PC7 | 0.0424 | 0.8934 |
| PC8 | 0.0268 | 0.9202 |
...

- **B4. K-Means Initialisation & Elbow Method:** Inertia across random_state 0..7 (n_init=1): [1277.93, 1278.76, 1277.93, 1277.93, 1279.97, 1278.76, 1282.46, 1278.76]. With n_init=1, inertia varies across random_state=0..7 because each seed places starting centres differently and can converge to different local minima; n_init=10 runs 10 independent initialisations and keeps the run with the lowest inertia. Across $k = 1 \dots 10$, inertia drops sharply until **$k = 3$** ($\approx 2314 \rightarrow 1659 \rightarrow 1278$), after which further increases give only small, linear reductions.
- **B5. Cluster Sizes & Real-Unit Centres ($k = 3$):** Cluster sizes: **65** (Cluster 0: moderate/light-bodied wines with lowest alcohol 12.25%, color_intensity 2.97, proline 510.17, magnesium 92.74, high hue 1.06), **51** (Cluster 1: high color_intensity 7.23, malic_acid 3.31, alcalinity_of_ash 21.24, nonflavanoid_phenols 0.45, lowest flavanoids 0.82 and hue 0.69), and **62** (Cluster 2: full-bodied wines with greatest proline 1100.23, magnesium 107.97, alcohol 13.68%, flavanoids 3.00, lowest alcalinity_of_ash 17.46).

| Feature | Cluster 0 | Cluster 1 | Cluster 2 |
| :--- | :---: | :---: | :---: |
| alcohol | 12.25 | 13.13 | 13.68 |
| malic_acid | 1.90 | 3.31 | 2.00 |
| ash | 2.23 | 2.42 | 2.47 |
| alcalinity_of_ash | 20.06 | 21.24 | 17.46 |
| magnesium | 92.74 | 98.67 | 107.97 |
| total_phenols | 2.25 | 1.68 | 2.85 |
| flavanoids | 2.05 | 0.82 | 3.00 |
| nonflavanoid_phenols | 0.36 | 0.45 | 0.29 |
| proanthocyanins | 1.62 | 1.15 | 1.92 |
| color_intensity | 2.97 | 7.23 | 5.45 |
| hue | 1.06 | 0.69 | 1.07 |
| od280/od315_of_diluted_wines | 2.80 | 1.70 | 3.16 |
| proline | 510.17 | 619.06 | 1100.23 |

- **B6. Cultivar Reveal & Agreement Comparison (results/B_agreement.csv):**

| True Cultivar \ Cluster (Scaled 13) | 0 | 1 | 2 | True Cultivar \ Cluster (Raw 13) | 0 | 1 | 2 | True Cultivar \ Cluster (Scaled PCA) | 0 | 1 | 2 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | 0 | 0 | 59 | **0** | 0 | 46 | 13 | **0** | 0 | 59 | 0 |
| **1** | 65 | 3 | 3 | **1** | 50 | 1 | 20 | **1** | 65 | 5 | 1 |
| **2** | 0 | 48 | 0 | **2** | 19 | 0 | 29 | **2** | 0 | 0 | 48 |

| Version | matched_wines | total_wines | agreement |
| :--- | :---: | :---: | :---: |
| Scaled data (13 feats) | 172 | 178 | 0.9663 |
| Raw data (13 feats) | 125 | 178 | 0.7022 |
| Scaled PCA (PC1 & PC2) | 172 | 178 | 0.9663 |

- **Bonus. Supervised KNN vs. Unsupervised Agreement:**

| Pipeline (test_size=0.25, random_state=42) | Test Accuracy |
| :--- | :---: |
| StandardScaler() + KNeighborsClassifier(5) | 0.9333 (42 / 45) |
| StandardScaler() + PCA(2) + KNeighborsClassifier(5) | 0.9333 (42 / 45) |

**Snakefile pipeline**
- Four rules (all, fetch, session_a, session_b) automate data download and both analysis scripts.
- **Reproducing command:** snakemake --cores 1 (or MPLBACKEND=Agg snakemake --cores 1 to save plots without GUI popups).
- **Re-running with no changes:** Snakemake reports Nothing to be done (all requested files are present and up to date) because all target files exist and no input timestamps are newer than their outputs.
- **Changing a hyperparameter in sessionA.py:** Only session_a reruns; session_b does not rerun because its inputs (sessionB.py) did not change, and fetch does not rerun because data/concrete.csv is already present and its rule has no modified script inputs.

**Conclusion**
- Unscaled PC1 (99.81% variance) cannot be accepted as the main chemical difference because it reflects proline's large measurement units rather than true chemistry. Standardising puts all 13 features on equal scale, where PC1 contrasts polyphenol-rich wines against acidic/high-alkalinity wines and PC2 separates high-alcohol, deeply coloured wines from lighter ones.
- k = 3 is selected at the elbow of the inertia curve where capturing additional clusters becomes unnecessary. We cannot simply minimise inertia because inertia monotonically decreases to 0 at k = 178 (one cluster per wine), losing all grouping structure.
- Standardised K-Means recovers the three cultivars with 96.6% agreement (and PC1–PC2 K-Means achieves 96.6%), whereas raw K-Means drops to 70.2% due to proline dominance. Achieving 96.6% agreement without seeing labels shows that the three grape cultivars possess naturally distinct chemical signatures.
- Comparing Bonus test accuracy (93.3%, 42/45) directly with previous agreement (96.6%, 172/178) is not completely fair: evaluated K-Means in-sample on all 178 wines using post-hoc majority matching, whereas the fitted StandardScaler(), PCA, and KNN strictly on 133 training wines and evaluated on 45 unseen test wines (where 1–2 borderline wines shift accuracy by 2.2%-4.4%) while using y_train labels directly.

## PW5 - Lab 5: Signal Processing (Earthquake Location & Magnitude Estimation)
**Dataset:** 2 seismograms (seismogram_A and seismogram_B), regional wave velocities vP = 6.2 km/s and vS = 3.6 km/s.

**What I built:**
- analyse.py to filter three-component seismic signals (0.5–10 Hz) via FFT/IFFT, compute 0.5 s moving-average envelopes, pick tP and tS arrival onsets, and calculate hypocentral distance R, peak ground velocity (PGV), and magnitude M into events.csv.
- report.py to read events.csv and generate a formatted earthquake summary in report.txt, and Snakefile to automate the workflow, plots, and tables saved in results/.

**Showed Data**
- **1. Record:** Starts with a quiet baseline, followed by a small P-wave burst and a much larger S-wave and surface-wave packet that gradually decays. First, weaker shaking (P-wave) is clearest on Z (vertical) since compressional waves arrive steeply from below; later, stronger shaking (S-wave) is largest on horizontal N and E channels since shear waves shake side-to-side. First 60 s zoom: station is not completely still; all three channels show continuous low-amplitude ambient noise (ocean microseisms, wind, local noise, drift).
- **2. The Spectrum:** 2(a): fftfreq(N, d=1/fs) maps array indices (0..N-1) to physical frequencies in Hz centered at 0 Hz; because Z is real-valued, its FFT is conjugate-symmetric and mirrored around 0 Hz. 2(b): On the quiet 60 s log-log spectrum, background ocean microseism noise peaks at 0.1–0.4 Hz, while the earthquake adds most of its energy in the 0.5–10 Hz band.
- **3. Inverse Transform & Manual Band-Pass Filter:** 3(a): np.allclose(np.fft.ifft(np.fft.fft(Z)).real, Z) is True, confirming exact invertibility so zeroing unwanted frequencies adds no artificial distortion. 3(b): Cut-offs a = 0.5 Hz and b = 10 Hz remove the 0.1–0.4 Hz microseism peak/drift and high-frequency noise outside the earthquake energy band. 3(c): Removed component (Z - Z_clean) shows continuous slow rolling waves (0.1–0.4 Hz microseisms and drift) plus a large long-period surface-wave packet after the S-wave.
- **4. The Envelope:** Too short (0.05 s, 5 samples): shorter than one wave cycle (0.1–2 s), so it still oscillates with individual wiggles and creates false peaks. Too long (5 s): smears energy 2.5 s backward and forward, rising before the P-wave arrives (corrupting tP), flattening peaks, and merging P and S arrivals.
- **5. Arrival Times — Onset vs. Maximum:** The maximum of env_H (ts_max) occurs several seconds after onset tS because wave energy builds up gradually through scattering and smoothing. Using the maximum gives a wrong distance because arrival times measure the first break of energy; since the S-wave builds up more slowly than the P-wave, peak-to-peak time inflates tS - tP and overestimates R.
- **6. Hypocentral Distance & Origin Time:** Seismogram A: tP = 108.42 s, tS = 144.08 s, R = 306.13 km, and origin time t0 = tP - R/vP = 59.04 s. A 1 s uncertainty in tS shifts R by dR = 1 / (1/3.6 - 1/6.2) = 8.58 km (~8.6 km).
- **7. The Spectrogram:** P-wave arrives first at tP with the highest frequencies (~4–8 Hz), S-wave second at tS with intermediate frequencies (~1.5–4 Hz) and stronger power, and surface waves last at the lowest frequencies (< 1 Hz). Unlike Step 2's single spectrum (which averages the whole record and loses timing), the spectrogram uses sliding windows (nperseg=256) to show frequency and time simultaneously.
- **8. The Magnitude:** +log10(R) compensates for geometric spreading and attenuation so stations at different distances measure the same magnitude M; ignoring it at twice the distance (2R) halves PGV (delta log10 PGV = -0.301) and underestimates M by log10(2)/0.55 = 0.55 units. At the same distance, increasing M by 1 increases log10(PGV) by 0.55, making PGV 10^0.55 = 3.55 times larger.
- **9. Comparison of Both Earthquakes:** Closer earthquake: seismogram_B (156.07 km vs. 306.13 km). Stronger earthquake: seismogram_A (M = 6.66 vs. M = 5.36).

| Record | tp (s) | ts (s) | Distance (km) | Peak Ground Velocity (cm/s) | Magnitude |
| :--- | :---: | :---: | :---: | :---: | :---: |
| seismogram_A | 108.42 | 144.08 | 306.13 | 1.5105 | 6.66 |
| seismogram_B | 84.25 | 102.43 | 156.07 | 0.5711 | 5.36 |

**Snakefile pipeline**
- Three rules (all, analyse, report) automate event parameter extraction and text report generation.
- Reproducing command: snakemake --cores 1 (after deleting results/, runs both analyse and report).
- Re-running with no changes: Snakemake reports Nothing to be done (all requested files are present and up to date) because all target files exist and no input timestamps are newer than their outputs.
- Changing only wording in report.py: Only report reruns (1 step); analyse is skipped because neither the CSV data files nor analyse.py changed.
- Changing cut-off b in analyse.py: Both analyse and report rerun (2 steps) because events.csv depends on analyse.py and report.txt depends on events.csv, keeping downstream results consistent without repeating upstream work when only formatting changes.

**Conclusion**
- Frequency-domain band-pass filtering (0.5–10 Hz) removes low-frequency ocean microseisms (0.1–0.4 Hz) and slow surface waves, isolating clean P- and S-wave arrivals on the vertical and horizontal channels respectively.
- Smoothing envelopes with a 0.5 s window balances noise suppression against time resolution, whereas 0.05 s leaves rapid carrier oscillations and 5 s smears energy forward and backward in time and corrupts tP.
- Picking arrival onsets rather than envelope peaks avoids overestimating tS - tP, and converting raw velocity from m/s to cm/s before applying the logarithmic attenuation correction yields consistent distance and magnitude estimates across both earthquakes (seismogram_B closer at 156.07 km, seismogram_A stronger at M = 6.66).

- **Bonus (Smartphone Seismometer — `phyphox`):**
  - **Time grid & spectrum:** np.diff(t) shows slightly uneven sampling intervals (min = 0.00163 s, max = 0.01078 s, mean = 0.00201 s, fs ≈ 497 Hz), resampled onto an even grid with np.interp. The raw FFT spectrum shows a strong spike at 0 Hz (~9.97 m/s^2) corresponding to Earth's constant gravitational acceleration.
  - **Detected drops (0.5 L bottle, 1–40 Hz filter, 0.3 s envelope):**

| Drop | Height (cm) | Time (s) | Peak Envelope A (m/s^2) | Energy mgh (J) | log10(mgh) | M_phone |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 10 | 11.14 | 0.18836 | 0.4905 | -0.3094 | 0.0000 |
| 2 | 20 | 16.37 | 0.25474 | 0.9810 | -0.0083 | 0.1311 |
| 3 | 40 | 20.84 | 0.17889 | 1.9620 | 0.2927 | -0.0224 |
| 4 | 80 | 24.55 | 0.35094 | 3.9240 | 0.5937 | 0.2702 |

  - **Observations & relation to Step 8:** Overall, M_phone increases linearly with log10(mgh) from 10 cm  to 80 cm , mirroring the logarithmic earthquake magnitude scale in Step 8 , where multiplying source energy by a constant factor adds a constant step in magnitude. 
  - Drop 3 (40 cm) dips below the trend because the bottle was dropped close to the phone without a `+log10(R)` distance correction, so minor variations in landing angle (in this case bottle lands on the bottom) or a few centimeters shift in impact distance reduce the vertical floor wave reaching the sensor.