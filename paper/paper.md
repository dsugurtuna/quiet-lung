# Patchy density in healthy looking lung goes with worse outcome in Covid and in cancer

**Ugur Tuna**, Cambridge, United Kingdom

December 2026. This is a preprint. Nobody has reviewed it yet. It is research and not a tool for patient care.

## Summary

**Background.** Most CT tools measure the sick part of the lung. I asked if the part that looks healthy also says something about what comes next.

**Methods.** This is a retrospective study of public chest CT scans from six groups of patients. In each scan I marked all dense tissue, stayed 16 mm away from it, and took out what position and vessels explain. The standard deviation of the density that is left is one number. I call it patchiness. I chose it on 529 people with Covid in France and 245 people in Istanbul, and never changed it again. Before I opened each test group I wrote down the question and the limit, and locked the file with a hash.

**Results.** One standard deviation more patchiness went with a breathing machine or death in other French Covid patients (518 people, odds ratio 1.88, 95% range 1.37 to 2.57) and in New York (175 people, 2.67, 1.51 to 4.71). It went with earlier death in lung cancer in the Netherlands (418 people, hazard ratio 1.28, 1.12 to 1.47) and in the United States (368 people, 1.42, 1.17 to 1.73). It also did in a US group with many kinds of cancer (313 people, 1.64, 1.26 to 2.12), where most of the signal came from ovary, lung and kidney cancer. Age, sex, lung size and dense tissue were held equal, and in cancer the stage too. In lung cancer it held in the lung without the tumour (1.27, 1.14 to 1.42). In the four cancer groups together it held with emphysema held equal (1.40, 1.25 to 1.58). It added little to the ranking of patients. The C-index went up by 0.008 to 0.024 in cancer. The same number did not say who would get a scar, whose spots would grow, who would lose breath faster in lung fibrosis, or whose lung would shrink after radiation.

**Conclusion.** Lung that looks healthy is not the same in everybody, and the difference goes with outcome in Covid and in cancer. The effect is small. It describes groups and not single patients. I do not know what the patches are.

## 1. Introduction

A chest CT shows the whole lung. Reports and most software look at the sick part. How large is the tumour? How much pneumonia is there? The rest often gets one word: normal.

There are reasons to look at the rest. In 6,808 adults from the general population, a larger share of dense lung went with earlier death over 12 years [1]. In lungs removed for pulmonary fibrosis, even the parts with the least damage had lost 57% of their smallest airways [2]. So a piece of lung can look fine and still be damaged.

Others have used this part of the scan before. Tan et al. measured the lung outside the pneumonia and told severe from moderate Covid in one hospital [3]. Yan et al. measured the lung outside the tumour and predicted survival in 661 people with lung cancer [4]. AlDalilah et al. measured the texture of the whole lung in 59 people with lung fibrosis. More uneven texture went with earlier death [5]. Harmouche et al. marked tissue that looks normal but is too dense, in 9,038 people from a US study of smokers. The quarter with the most of it had a 56% higher risk of death than the quarter with the least [6].

The closest work comes from one group in Auckland. John et al. measured how uneven the normal looking tissue is. In 520 people from the same US study, more uneven tissue went with worse breathing and a faster loss of breath [7]. In 20 people with lung fibrosis it was the other way round. There, more uneven tissue went with better gas transfer [8]. I come back to this in the discussion.

Each of these studies stayed with one kind of patient.

I asked a narrow question. Take one simple number, only from tissue that looks healthy. Fix it in one disease. Does it go with outcome in another disease, with no change?

## 2. Methods

### 2.1 People and scans

This is a retrospective cohort study. All scans are public and carry no names. Table 1 shows the six test groups. I took everybody who fit, so I did not plan the size of the groups.

- **France, Covid.** The STOIC2021 training set has 2,000 people, and 1,205 of them had a positive Covid test [9, 10]. They came to the emergency departments of 20 French university hospitals in March and April 2020. I split those in two at random, with the same share of severe cases on both sides. I used the open half to build the measure and the locked half to test it. The outcome is a breathing tube or death within one month.
- **New York, Covid.** I took the first chest CT between 7 days before and 3 days after admission from the Stony Brook data, which starts in February 2020 [11]. 216 people had one, and I could measure the lungs of 211. The outcome is a breathing machine or death.
- **Netherlands, lung cancer.** NSCLC-Radiomics has 422 people with a CT before radiation [12, 13]. The outcome is the time to death.
- **United States, lung cancer, surgery.** NSCLC Radiogenomics [14, 15]. The people were treated in two hospitals in California between 2008 and 2012. 189 people had a CT before surgery and follow up. I could measure 188.
- **United States, lung cancer, radiation.** The ACRIN 6668 trial tested PET scans in people with stage IIB to III cancer who had radiation and chemotherapy [16, 17]. It started in 2005 (NCT00083083). 196 people had a CT before treatment and follow up. I could measure 187.
- **United States, mixed cancers.** The Cancer Genome Atlas (TCGA) and the Clinical Proteomic Tumor Analysis Consortium (CPTAC) hold chest CT scans of people with many kinds of cancer [21, 22]. 499 people had one that I could use, and I could measure 471. 359 of them had follow up and were not known to be scanned more than 90 days after the diagnosis. The outcome is the time from the diagnosis to death.

The pages of the Dutch and the mixed data do not say when the scans were made.

I left out people who already had a tube in the windpipe on the first scan (18 in France, 3 in New York) and people with too little healthy looking tissue (66 in France, 31 in New York, 4 in the Netherlands, 1 in the US). In New York I left out slices thicker than 3 mm (2 people). In the US lung cancer groups I left out slices thicker than 5 mm (2 people) and lungs smaller than 1.5 litres (4 people), because there a part of the lung was cut off. In the mixed group I did the same. There 10 people had too little healthy looking tissue, 22 had small lungs, 13 had thick slices, and one lacked another measure that the same exam needed.

**Table 1. The people in the six test groups.** Numbers are medians, with the middle half of the people in brackets.

| | France, Covid | New York, Covid | Netherlands, lung cancer | US, lung cancer, surgery | US, lung cancer, radiation | US, mixed cancers |
| --- | --- | --- | --- | --- | --- | --- |
| People | 518 | 175 | 418 | 187 | 181 | 313 |
| Age | 65 (55 to 75) | 60 (49 to 76) | 68 (61 to 76) | 69 (64 to 75) | 66 (59 to 71) | 62 (52 to 70) |
| Men | 59% | 61% | 69% | 65% | 66% | 52% |
| Bad outcomes | 106 (20%) | 32 (18%) | 370 (89%) | 56 (30%) | 138 (76%) | 117 (37%) |
| Days to death or last contact | | | 546 (261 to 1,397) | 1,222 (675 to 1,852) | 604 (274 to 1,062) | 1,004 (496 to 1,590) |
| Lung size, litres | 3.4 (2.6 to 4.3) | 3.1 (2.4 to 3.9) | 3.7 (3.0 to 4.6) | 4.7 (4.0 to 5.7) | 4.4 (3.7 to 5.4) | 4.2 (3.1 to 5.3) |
| Dense tissue, ml | 84 (32 to 175) | 72 (28 to 156) | 48 (21 to 98) | 13 (6 to 32) | 28 (12 to 64) | 16 (6 to 45) |
| Healthy looking tissue in the score, ml | 535 (229 to 1,023) | 485 (193 to 917) | 858 (510 to 1,202) | 1,514 (1,125 to 2,049) | 1,260 (894 to 1,745) | 1,175 (710 to 1,769) |
| Step between slices, mm | 0.8 (0.6 to 0.8) | 1.25 (1 to 1.25) | 3 (3 to 3) | 1.25 (1 to 1.25) | 5 (2.5 to 5) | 5 (2.5 to 5) |
| Patchiness, HU | 14.2 (11.5 to 17.2) | 13.1 (11.1 to 15.8) | 16.9 (14.7 to 20.6) | 12.8 (10.4 to 15.3) | 15.4 (13.4 to 18.0) | 13.1 (11.5 to 15.2) |

French ages come in steps of ten years. 22 people in the Netherlands and 40 in the mixed group had no age, and I gave them the median. In the Netherlands 42 people had no tumour type. In the US surgery group 45 people had no T and N stage, and in the mixed group 8 had no stage. The models have a separate mark for that.

### 2.2 The measure

HU is the brightness scale of CT. Air is -1000 and water is 0.

1. Every scan becomes a volume with 2 mm voxels.
2. The code finds the air in the chest, takes out the windpipe, and closes the right and the left lung one by one. Then it stretches the lungs to one common grid with 4 mm steps.
3. A 10 mm median filter hides noise and small vessels.
4. Dense tissue is everything above -700 HU in pieces larger than 0.3 ml. That takes in pneumonia, tumours, scars and collapsed lung.
5. Healthy looking tissue is more than 16 mm away from any dense tissue and darker than -730 HU. It also lies more than 4 mm under the lung surface, more than 28 mm away from the middle of the chest, and outside a fixed map of the big vessels. The code asks for at least 700 grid points.
6. A least squares model with 20 terms takes out what normal anatomy explains: height, front to back, distance from the surface and from the middle, side, and the vessels nearby.
7. Patchiness is the standard deviation of what is left.

An even lung scores about 11 HU and a patchy lung about 17 HU. Figure 1 shows one of each. One scan takes about six seconds on a small machine with no GPU.

![Two pairs of lungs that look the same. In the pair on the left the healthy tissue is even, in the pair on the right it is patchy](../figures/two_lungs.png)

**Figure 1. Two people before lung cancer surgery.** On the scans the two pairs of lungs look alike. The coloured pictures show only the healthy looking tissue, after position and vessels are taken out. The person on the left scores 12 HU and the person on the right 18 HU. Images from NSCLC Radiogenomics [14], CC BY 3.0.

### 2.3 How I chose it

I tried 108 versions on the open half of the French data (529 people that I could measure) and on the open half of a group from Istanbul (245 people from CT-RATE [18]). They used other limits for dense tissue, other filters, and other ways to sum up the unevenness. I picked one and fixed it. The open halves are not part of any result below.

### 2.4 Rules before results

Before each exam I wrote down the question, the people, the model and the limit for success. I locked the note and the code with SHA-256 hashes. I opened each exam once. The four notes behind the main results are in the repository, in Turkish, just as I locked them.

The direction was fixed too. More patchy had to mean worse. The limits were z of 2.0 or more in France and in the Netherlands, and 1.64 or more in New York, in the two US lung cancer groups together and in the mixed group. The US lung cancer exam also asked for the same direction in both groups. The mixed group was a side question of a note about another measure. That measure is not part of this paper. Its result is in the repository too.

The locks live in my own files. Nobody outside kept the time. So this is not a public preregistration. I wrote the four notes and opened the exams on one day, 23 December 2026.

### 2.5 Statistics

I turned every continuous measure into ranks inside its group, and the ranks into normal scores. One wild value cannot carry a result this way. One step is one standard deviation.

- **Covid.** Logistic regression. Held equal: age, age squared, sex, lung size, mean lung density, the volume of dense tissue above -700, -600 and -450 HU, and its mean density.
- **Lung cancer, Netherlands.** Cox regression. Held equal: age, age squared, sex, T, N and overall stage, tumour type, the tumour volume that doctors drew by hand, lung size, mean lung density, and the same four measures of dense tissue.
- **Lung cancer, United States.** Cox regression. Held equal: age, age squared, sex, lung size, dense tissue above -700 HU, two measures of scanner noise and the step between slices. In the surgery group also T stage, N stage and hospital. In the radiation group also stage IIIB and fitness in daily life. This list is shorter because fewer people died. I fixed it before I opened the exam.
- **Mixed cancers, United States.** Cox regression with one stratum for each kind of cancer. So a person is only compared with people who have the same kind. All lung cancer collections are one stratum. Collections with fewer than 5 deaths are one stratum too. Held equal: age, age squared, sex, stage, lung size, dense tissue above -700 HU, two measures of scanner noise and the step between slices.

I joined groups by the inverse of their variance. The ranges are 95%.

To see how much patchiness adds, I ranked each person with a model that had not seen them. I did this with and without patchiness, with ten-fold cross-validation and small weights (ridge). I report the AUC for Covid and the C-index for cancer. Both say how often the model ranks two people right, and 0.5 is a coin toss. I also trained the Covid model on the open French half and used it on the other two groups with no change.

After the exams I put three simple rivals in the place of patchiness, in the same tissue: the share of emphysema (below -950 HU), the middle (median) density, and the spread of density with nothing taken out. I added a fourth one later: that spread divided by the middle density. It is close to the coefficient of variation that John et al. used in lung fibrosis [8].

### 2.6 Tools

I used Python 3.13 with NumPy, SciPy, scikit-learn and statsmodels. Most of the American and Dutch scans came from the NCI Imaging Data Commons [19]. AI tools, mostly Claude Code, wrote much of the code, ran much of the analysis and helped to write this text.

### 2.7 Ethics

I used only public scans and public tables. They carried no names before I got them. I did not contact any patient, and I did not ask an ethics committee.

## 3. Results

### 3.1 More patchiness, worse outcome

The five main questions passed their limits (Table 2, Figure 2).

**Table 2. One standard deviation more patchiness and the outcome.**

| Group | People | Bad outcomes | Ratio (95% range) | z | Limit |
| --- | --- | --- | --- | --- | --- |
| France, Covid, locked half | 518 | 106 | odds 1.88 (1.37 to 2.57) | 3.9 | 2.0 |
| New York, Covid | 175 | 32 | odds 2.67 (1.51 to 4.71) | 3.4 | 1.64 |
| Netherlands, lung cancer | 418 | 370 | hazard 1.28 (1.12 to 1.47) | 3.5 | 2.0 |
| US, lung cancer, both groups | 368 | 194 | hazard 1.42 (1.17 to 1.73) | 3.5 | 1.64 |
| of these, surgery | 187 | 56 | hazard 1.48 (1.02 to 2.14) | 2.1 | same direction |
| of these, radiation | 181 | 138 | hazard 1.40 (1.11 to 1.76) | 2.9 | same direction |
| US, mixed cancers | 313 | 117 | hazard 1.64 (1.26 to 2.12) | 3.7 | 1.64 |

![One step more patchiness and the risk in six groups](../figures/exams.png)

**Figure 2. One step more patchiness and the risk of a bad outcome.** The points are the ratios of Table 2 and the lines are 95% ranges.

The three lung cancer groups together give a hazard ratio of 1.33 (1.18 to 1.48, z 4.9). With the mixed group it is 1.37 (1.24 to 1.52, z 6.0, 1,099 people, 681 deaths). The signal was strongest in the first year (1.61, 1.37 to 1.90, 252 deaths) and weaker after that.

It does not come from what I held equal. With nothing held equal all six groups point the same way. The odds ratio is 1.69 (1.34 to 2.12) in France and 2.26 (1.45 to 3.52) in New York. The hazard ratio is 1.14 (1.02 to 1.27) in the Netherlands, 1.55 (1.17 to 2.06) in the US surgery group, 1.34 (1.11 to 1.62) in the US radiation group and 1.53 (1.25 to 1.89) in the mixed group.

Figure 3 shows the raw shares. In the French Covid group, 8% of the people in the most even quarter and 25% in the patchiest quarter had a bad outcome. In New York it was 4% and 32%. After lung cancer surgery 19% and 43% died, and in the mixed group 28% and 47%. In the Netherlands the raw shares hardly differ (83% and 93%).

![Share of people with a bad outcome in each quarter of patchiness](../figures/quarters.png)

**Figure 3. Bad outcomes in each quarter of patchiness, with nothing held equal.** The Covid quarters use limits from the open French half (11.2, 13.7 and 16.5 HU). The cancer quarters are made inside each group.

### 3.2 It does not come from the tumour

In lung cancer I measured only the lung without the tumour. The hazard ratio was 1.27 for the three groups together (1.14 to 1.42, 768 people, z 4.4). For the two US groups this was a locked question, and it passed (1.35, 1.12 to 1.62, z 3.1). In the Netherlands I looked at it after I had opened the exam.

The two lungs of one person also had similar scores. The rank correlation between right and left was 0.64 to 0.86 in the six groups.

### 3.3 Which kinds of cancer?

I locked one question for the mixed group: does it hold in all of them together? It did. After that I looked at each kind (Table 3). These groups are small, so they cannot say where it works and where it does not.

**Table 3. The mixed group, one kind of cancer at a time.** I looked at this after the exam.

| Kind of cancer | People | Died | Hazard ratio (95% range) | z |
| --- | --- | --- | --- | --- |
| Ovary | 39 | 19 | 6.50 (2.12 to 19.91) | 3.3 |
| Lung | 63 | 19 | 2.62 (1.07 to 6.39) | 2.1 |
| Kidney, clear cell | 83 | 29 | 1.49 (0.96 to 2.33) | 1.8 |
| All other kinds | 128 | 50 | 1.09 (0.68 to 1.76) | 0.4 |
| Everybody but lung cancer | 250 | 98 | 1.55 (1.16 to 2.06) | 3.0 |

Ovary, lung and kidney cancer carry the signal. In the other 128 people there is next to nothing. It does not hang on one kind. I left out each kind in turn, and the hazard ratio stayed between 1.46 and 1.72, with z of 2.6 or more. Without ovary cancer it was the lowest.

### 3.4 Is it something simpler?

It is not only emphysema. With emphysema held equal the hazard ratio was 1.40 (1.25 to 1.58) for the four cancer groups. In the two US lung cancer groups it fell from 1.42 to 1.31 (1.05 to 1.63), so a part of the signal there can be emphysema.

After the exams I tried harder to break it. In Covid I held scanner noise, slices, emphysema, vessels and body size equal at once. z was still 3.2 in France and 2.6 in New York. In the US lung cancer groups I held emphysema equal together with 14 measures of the body and the scan, such as muscle, fat, bone and contrast. There the hazard ratio fell to 1.27 and z to 1.9. That is the weakest result I got in these groups. In the mixed group I did much the same and it stayed at 1.67 (1.23 to 2.27). There I also took out 40 scans where a part of the lung was cut off or where air from the bowel got into the measure. It stayed at 1.63 (1.22 to 2.16).

The simple rivals also said something, but less (Table 4).

**Table 4. Simple rivals in the place of patchiness.** The four cancer groups together, same model.

| One standard deviation more of | People | Hazard ratio (95% range) | z |
| --- | --- | --- | --- |
| Patchiness | 1,099 | 1.37 (1.24 to 1.52) | 6.0 |
| Spread of density divided by the middle density | 1,087 | 1.30 (1.16 to 1.46) | 4.5 |
| Spread of density, nothing taken out | 1,087 | 1.22 (1.11 to 1.35) | 4.0 |
| Middle density | 1,087 | 0.80 (0.69 to 0.94) | -2.7 |
| Share of emphysema | 1,087 | 1.14 (1.02 to 1.28) | 2.3 |

I also held the whole spread of density in the lungs equal, as eight components. In the Netherlands this was a locked question. Patchiness stayed clear of zero, with z of 3.2 in France, 3.2 in New York, 3.2 in the Netherlands and 2.9 in the two US lung cancer groups. I did not do this in the mixed group. The numbers in this paragraph and in the one about breaking it come from my own runs. The measures behind them are not in the open tables.

### 3.5 How much does it add?

Not much (Table 5).

**Table 5. How often the model ranks two people right.** Everybody is ranked by a model that has not seen them.

| Group | Patchiness alone | Everything else | Everything else and patchiness |
| --- | --- | --- | --- |
| Netherlands, lung cancer | 0.52 | 0.582 | 0.590 |
| US, lung cancer, surgery | 0.61 | 0.661 | 0.672 |
| US, lung cancer, radiation | 0.57 | 0.585 | 0.609 |
| US, mixed cancers | 0.60 | 0.675 | 0.691 |
| France, Covid | | 0.712 | 0.737 |
| New York, Covid | | 0.482 | 0.631 |
| New York, model from France | | 0.602 | 0.663 |

In France the gain could be luck (-0.005 to 0.056). In New York, with the French model, it was 0.003 to 0.120.

### 3.6 What it did not say

I asked 14 locked questions about patchiness. Eight passed and six failed. Table 6 shows five of the failures. The sixth asked whether the first scan shows where tomorrow's spots will be. It does not, once you know where today's spots are.

**Table 6. Questions that failed.**

| Question | Data | People | Result | Limit |
| --- | --- | --- | --- | --- |
| Who will have a scar in a later report? | Istanbul | 251 | z 0.8 | 2.0 |
| Whose spots will grow in 3 to 30 days? | Istanbul | 330 | t 0.35 | 2.0 |
| Who will get spots after a clean scan? | Istanbul | 316 | t 1.40 | 2.33 |
| Who loses breath faster in lung fibrosis? | OSIC [20] | 164 | t -1.91 | -1.96 |
| Whose lung shrinks after radiation? | ACRIN 6668 | 87 | t 0.49 | 1.96 |

The first row matters. The first exam had two main parts, France and Istanbul. France passed and Istanbul failed. By my own rule that exam is half a success.

## 4. Discussion

One simple number from healthy looking lung went with outcome in Covid. The same number, with no change, went with earlier death in three groups with lung cancer and in one group with many kinds of cancer. In lung cancer it held in the lung on the other side of the tumour. It was more than emphysema and more than the middle density.

It is not a good predictor. Alone it ranks two cancer patients right 52 to 61% of the time. Yan et al. chose 8 of 824 features from the lung outside the tumour. In 229 people from the same Dutch centre they reached a C-index of 0.65 [4]. My number reaches 0.52 there. The best deep learning model of the STOIC2021 challenge reached an AUC of 0.815 [10]. My model reached 0.737, on other people from the same French study. If you want the best prediction, use theirs.

So what is new? Not the idea of looking outside the disease. Others did that [3, 4, 6]. Not the idea of measuring how uneven that part is. John et al. did that [7, 8]. What I add is a test that could fail. I chose one number, locked it, and used it with no change in other people with Covid and in four groups with cancer. Each time I asked who dies or needs a breathing machine. I did not find a study that did this. That does not mean there is none.

What are the patches? I do not know. Early disease, small airways that trap air, blood that flows unevenly, and years of smoking could all look like this. A moving heart or diaphragm can also paint flat bands into a scan. These data cannot tell them apart.

The failures say something as well. Patchiness went with outcome when the outcome was death or a breathing machine. It said nothing when I asked what the lung itself will do next: scars, spots, breath or shrinking. It may tell how much a person can take, and not where the disease will go. That is a guess and not a result.

### One study says the opposite

In the 20 people with lung fibrosis of John et al., more uneven tissue went with better gas transfer, not worse [8]. I looked into this after the exams. So the next lines are a hint and not a locked result.

The way of measuring does not seem to be the reason. In my groups the measure that is close to theirs pointed the same way as patchiness. In the four cancer groups it gave a hazard ratio of 1.30 (Table 4). In the two Covid groups together it gave an odds ratio of 1.47 (1.13 to 1.90), and patchiness 2.04 (1.55 to 2.69). I did not try their second measure, a quadtree.

The disease may be the reason. In the fibrosis data I compared patchiness with the first breathing test (FVC, as a share of the expected value). I held age, sex, smoking, dense tissue, noise and slices equal. Patchier lungs had the better test (164 people, t 2.7). That is the direction of John et al. too. Then I held lung size equal too, and the link was gone (t -0.5). Big lungs look patchier, here and in all six of my groups. In fibrosis the lung shrinks, so a big lung is a good sign.

In my exams lung size is held equal from the start. I do not know if lung size also explains the result of John et al. I could only read the abstract of their paper. But do not carry my result over to lung fibrosis. There, a patchy lung can simply be a bigger lung.

### Limits

- **It needs healthy looking tissue.** I could not measure 66 of 584 people in France and 31 of 206 in New York. They were sicker than the others. 42% of them had a bad outcome in France and 32% in New York, against 21% and 18% of the rest.
- **The scanner matters.** Noise, slices and picture filters change the number. I compared people only inside their own group. A score from one scanner should not be compared with a score from another. In the US lung cancer groups I also compared only people from the same scanner model. The hazard ratio was 1.29 to 1.48 there, depending on how I made the ranks.
- **Lung size matters.** Big lungs look patchier (rank correlation 0.14 to 0.44 in the six groups). In the Netherlands people with big lungs also lived longer. With nothing held equal the hazard ratio there was 1.14 (1.02 to 1.27). The gap opens when lung size is held equal.
- **Some things are missing.** The Dutch and the mixed data do not say who smoked. None of the models knows the details of the treatment after the scan.
- **The mixed group is mixed.** I know the day of the scan for only 5 of the 313 people. The time counts from the diagnosis, and some people may have been scanned later. The numbers for each kind of cancer are small.
- **New York is small.** It had only 32 bad outcomes, so the ratio of 2.67 is not precise.
- **I tested the simple rivals after the exams.** Nobody should read Table 4 as a locked result. The same goes for Table 3.
- **I worked alone.** No radiologist took part.

### What should come next

Somebody else should run it. The code scores one scan in a few seconds, and the exams run again from the open tables in about 15 seconds. The most useful test would be a group with scans taken twice on the same day, to see how steady the number is, and a group with breathing tests, to see what the patches are.

## Data and code

Code, locked notes, all results and the tables without names are at <https://github.com/dsugurtuna/quiet-lung>. The scans are public, and the links and licences are in `DATA_SOURCES.md`. I may not share the Istanbul and the fibrosis data, so for those I give only totals. The people in these scans gave their data to research. Thank you.

## References

1. Podolanczuk AJ, Oelsner EC, Barr RG, et al. High attenuation areas on chest computed tomography in community-dwelling adults: the MESA study. *European Respiratory Journal* 48(5), 1442-1452 (2016). <https://doi.org/10.1183/13993003.00129-2016>
2. Verleden SE, Tanabe N, McDonough JE, et al. Small airways pathology in idiopathic pulmonary fibrosis: a retrospective cohort study. *Lancet Respiratory Medicine* 8(6), 573-584 (2020). <https://doi.org/10.1016/S2213-2600%2819%2930356-X>
3. Tan HB, Xiong F, Jiang YL, et al. The study of automatic machine learning base on radiomics of non-focus area in the first chest CT of different clinical types of COVID-19 pneumonia. *Scientific Reports* 10, 18926 (2020). <https://doi.org/10.1038/s41598-020-76141-y>
4. Yan M, Zhang Z, Tian J, et al. Whole lung radiomic features are associated with overall survival in patients with locally advanced non-small cell lung cancer treated with definitive radiotherapy. *Radiation Oncology* 20, 9 (2025). <https://doi.org/10.1186/s13014-025-02583-1>
5. AlDalilah Y, Ganeshan B, Endozo R, et al. Filtration-histogram based texture analysis and CALIPER based pattern analysis as quantitative CT techniques in idiopathic pulmonary fibrosis: head-to-head comparison. *British Journal of Radiology* 95(1134), 20210957 (2022). <https://doi.org/10.1259/bjr.20210957>
6. Harmouche R, Ash SY, Putman RK, et al. Objectively Measured Chronic Lung Injury on Chest CT. *Chest* 156(6), 1149-1159 (2019). <https://doi.org/10.1016/j.chest.2019.05.020>
7. John J, Burrowes KS, Bhatt SP, et al. Heterogeneity in Normal-Appearing Lung Tissue is Similar Between COPD and Smokers, and Predicts Morbidity and Progression in COPD. *Academic Radiology* 32(12), 7573-7580 (2025). <https://doi.org/10.1016/j.acra.2025.08.016>
8. John J, Clark AR, Kumar H, et al. Evaluating Tissue Heterogeneity in the Radiologically Normal-Appearing Tissue in IPF Compared to Healthy Controls. *Academic Radiology* 31(4), 1676-1685 (2024). <https://doi.org/10.1016/j.acra.2023.08.046>
9. Revel MP, Boussouar S, de Margerie-Mellon C, et al. Study of Thoracic CT in COVID-19: The STOIC Project. *Radiology* 301(1), E361-E370 (2021). <https://doi.org/10.1148/radiol.2021210384>
10. Boulogne LH, Lorenz J, Kienzle D, et al. The STOIC2021 COVID-19 AI challenge: Applying reusable training methodologies to private data. *Medical Image Analysis* 97, 103230 (2024). <https://doi.org/10.1016/j.media.2024.103230>
11. Saltz J, Saltz M, Prasanna P, et al. Stony Brook University COVID-19 Positive Cases [Data set]. The Cancer Imaging Archive (2021). <https://doi.org/10.7937/TCIA.BBAG-2923>
12. Aerts HJWL, Wee L, Rios Velazquez E, et al. Data From NSCLC-Radiomics [Data set]. The Cancer Imaging Archive (2014). <https://doi.org/10.7937/K9/TCIA.2015.PF0M9REI>
13. Aerts HJWL, Velazquez ER, Leijenaar RTH, et al. Decoding tumour phenotype by noninvasive imaging using a quantitative radiomics approach. *Nature Communications* 5, 4006 (2014). <https://doi.org/10.1038/ncomms5006>
14. Bakr S, Gevaert O, Echegaray S, et al. Data for NSCLC Radiogenomics [Data set]. The Cancer Imaging Archive (2017). <https://doi.org/10.7937/K9/TCIA.2017.7hs46erv>
15. Bakr S, Gevaert O, Echegaray S, et al. A radiogenomic dataset of non-small cell lung cancer. *Scientific Data* 5, 180202 (2018). <https://doi.org/10.1038/sdata.2018.202>
16. Kinahan P, Muzi M, Bialecki B, Herman B, Coombs L. Data from the ACRIN 6668 Trial NSCLC-FDG-PET [Data set]. The Cancer Imaging Archive (2019). <https://doi.org/10.7937/tcia.2019.30ilqfcl>
17. Machtay M, Duan F, Siegel BA, et al. Prediction of survival by [18F]fluorodeoxyglucose positron emission tomography in patients with locally advanced non-small-cell lung cancer undergoing definitive chemoradiation therapy: results of the ACRIN 6668/RTOG 0235 trial. *Journal of Clinical Oncology* 31(30), 3823-3830 (2013). <https://doi.org/10.1200/JCO.2012.47.5947>
18. Hamamci IE, Er S, Wang C, et al. Generalist foundation models from a multimodal dataset for 3D computed tomography. *Nature Biomedical Engineering* 10(8), 1610-1628 (2026). <https://doi.org/10.1038/s41551-025-01599-y>
19. Fedorov A, Longabaugh WJR, Pot D, et al. NCI Imaging Data Commons. *Cancer Research* 81(16), 4188-4193 (2021). <https://doi.org/10.1158/0008-5472.CAN-21-0950>
20. Open Source Imaging Consortium. OSIC Pulmonary Fibrosis Progression. Kaggle (2020). <https://www.kaggle.com/c/osic-pulmonary-fibrosis-progression>
21. The Cancer Genome Atlas Research Network. Chest CT scans from 14 collections, such as the Kidney Renal Clear Cell Carcinoma Collection (TCGA-KIRC) [Data set]. The Cancer Imaging Archive (2016). <https://doi.org/10.7937/K9/TCIA.2016.V6PBVTDR>. All 14 are in `DATA_SOURCES.md`.
22. National Cancer Institute Clinical Proteomic Tumor Analysis Consortium (CPTAC). Chest CT scans from 5 collections, such as the Pancreatic Ductal Adenocarcinoma Collection (CPTAC-PDA) [Data set]. The Cancer Imaging Archive (2018). <https://doi.org/10.7937/K9/TCIA.2018.SC20FO18>. All 5 are in `DATA_SOURCES.md`.
