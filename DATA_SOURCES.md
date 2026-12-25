# Data sources, credits and licences

This repo holds code, tests, figures and tables of numbers. It does not hold scans, names or radiology reports. The figure at the top of the README shows slices of two public scans (NSCLC Radiogenomics, CC BY 3.0).

The MIT licence in [LICENSE](LICENSE) covers the code and the text. It does not cover the data. Each table keeps the licence of the data it was made from. The list is in [tables/README.md](tables/README.md).

## What I used

| Data | What I used it for | Where it is | Licence |
| --- | --- | --- | --- |
| STOIC2021 training set | Covid in France, 1,205 people | [registry.opendata.aws/stoic2021-training](https://registry.opendata.aws/stoic2021-training/) | CC BY-NC 4.0 |
| COVID-19-NY-SBU | Covid in New York, 211 people | [doi.org/10.7937/TCIA.BBAG-2923](https://doi.org/10.7937/TCIA.BBAG-2923) | CC BY 4.0 |
| NSCLC-Radiomics | Lung cancer in the Netherlands, 422 people | [doi.org/10.7937/K9/TCIA.2015.PF0M9REI](https://doi.org/10.7937/K9/TCIA.2015.PF0M9REI) | CC BY-NC 3.0 |
| NSCLC Radiogenomics | Lung cancer in the US, surgery, 188 people, and the figure at the top | [doi.org/10.7937/K9/TCIA.2017.7hs46erv](https://doi.org/10.7937/K9/TCIA.2017.7hs46erv) | CC BY 3.0 |
| ACRIN 6668 (ACRIN-NSCLC-FDG-PET) | Lung cancer in the US, radiation, 187 people | [doi.org/10.7937/tcia.2019.30ilqfcl](https://doi.org/10.7937/tcia.2019.30ilqfcl) | CC BY 3.0 |
| The Cancer Genome Atlas (TCGA), 14 collections | Mixed cancers in the US, 316 people | [list below](#the-mixed-cancers) | CC BY 3.0 |
| Clinical Proteomic Tumor Analysis Consortium (CPTAC), 5 collections | Mixed cancers in the US, 43 people | [list below](#the-mixed-cancers) | CC BY 4.0 |
| National Lung Screening Trial (NLST) | The shake, the pulse and the breath | [doi.org/10.7937/TCIA.HMQ8-J677](https://doi.org/10.7937/TCIA.HMQ8-J677) | CC BY 4.0 |
| TotalSegmentator tables made from NLST | Organ shapes for the breath | [doi.org/10.5281/zenodo.8347011](https://doi.org/10.5281/zenodo.8347011) | CC BY 4.0 |
| CT-RATE | Istanbul. Only summary numbers are here | [huggingface.co/datasets/ibrahimhamamci/CT-RATE](https://huggingface.co/datasets/ibrahimhamamci/CT-RATE) | CC BY-NC-SA 4.0. Non-commercial research only, access on request |
| OSIC Pulmonary Fibrosis Progression | Fibrosis scans. Only summary numbers are here | [kaggle.com/c/osic-pulmonary-fibrosis-progression](https://www.kaggle.com/c/osic-pulmonary-fibrosis-progression) | Competition rules |

Most of the American and Dutch scans came through the [NCI Imaging Data Commons](https://portal.imaging.datacommons.cancer.gov/). The licences of the mixed cancers are the ones it gives for each scan.

What I changed: I turned every scan into the numbers in `tables/`. For the figure I put the two scans on the same scale, cut out one slice of each and coloured the healthy looking part.

## The mixed cancers

| Collection | Cancer | People in the table | Where it is |
| --- | --- | --- | --- |
| TCGA-KIRC | Kidney, clear cell | 107 | [doi.org/10.7937/K9/TCIA.2016.V6PBVTDR](https://doi.org/10.7937/K9/TCIA.2016.V6PBVTDR) |
| TCGA-OV | Ovary | 49 | [doi.org/10.7937/K9/TCIA.2016.NDO1MDFQ](https://doi.org/10.7937/K9/TCIA.2016.NDO1MDFQ) |
| TCGA-LUSC | Lung, squamous cell | 32 | [doi.org/10.7937/K9/TCIA.2016.TYGKKFMQ](https://doi.org/10.7937/K9/TCIA.2016.TYGKKFMQ) |
| TCGA-UCEC | Womb | 25 | [doi.org/10.7937/K9/TCIA.2016.GKJ0ZWAC](https://doi.org/10.7937/K9/TCIA.2016.GKJ0ZWAC) |
| TCGA-LIHC | Liver | 24 | [doi.org/10.7937/K9/TCIA.2016.IMMQW8UQ](https://doi.org/10.7937/K9/TCIA.2016.IMMQW8UQ) |
| TCGA-BLCA | Bladder | 19 | [doi.org/10.7937/K9/TCIA.2016.8LNG8XDR](https://doi.org/10.7937/K9/TCIA.2016.8LNG8XDR) |
| TCGA-LUAD | Lung, adenocarcinoma | 16 | [doi.org/10.7937/K9/TCIA.2016.JGNIHEP5](https://doi.org/10.7937/K9/TCIA.2016.JGNIHEP5) |
| TCGA-STAD | Stomach | 15 | [doi.org/10.7937/K9/TCIA.2016.GDHL9KIM](https://doi.org/10.7937/K9/TCIA.2016.GDHL9KIM) |
| TCGA-KIRP | Kidney, papillary | 8 | [doi.org/10.7937/K9/TCIA.2016.ACWOGBEF](https://doi.org/10.7937/K9/TCIA.2016.ACWOGBEF) |
| TCGA-COAD | Colon | 7 | [doi.org/10.7937/K9/TCIA.2016.HJJHBOXZ](https://doi.org/10.7937/K9/TCIA.2016.HJJHBOXZ) |
| TCGA-KICH | Kidney, chromophobe | 5 | [doi.org/10.7937/K9/TCIA.2016.YU3RBCZN](https://doi.org/10.7937/K9/TCIA.2016.YU3RBCZN) |
| TCGA-ESCA | Oesophagus | 4 | [doi.org/10.7937/K9/TCIA.2016.VPTNRGFY](https://doi.org/10.7937/K9/TCIA.2016.VPTNRGFY) |
| TCGA-SARC | Sarcoma | 3 | [doi.org/10.7937/K9/TCIA.2016.CX6YLSUX](https://doi.org/10.7937/K9/TCIA.2016.CX6YLSUX) |
| TCGA-PRAD | Prostate | 2 | [doi.org/10.7937/K9/TCIA.2016.YXOGLM4Y](https://doi.org/10.7937/K9/TCIA.2016.YXOGLM4Y) |
| CPTAC-PDA | Pancreas | 11 | [doi.org/10.7937/K9/TCIA.2018.SC20FO18](https://doi.org/10.7937/K9/TCIA.2018.SC20FO18) |
| CPTAC-LSCC | Lung, squamous cell | 10 | [doi.org/10.7937/K9/TCIA.2018.6EMUB5L2](https://doi.org/10.7937/K9/TCIA.2018.6EMUB5L2) |
| CPTAC-UCEC | Womb | 10 | [doi.org/10.7937/K9/TCIA.2018.3R3JUISW](https://doi.org/10.7937/K9/TCIA.2018.3R3JUISW) |
| CPTAC-CCRCC | Kidney, clear cell | 6 | [doi.org/10.7937/K9/TCIA.2018.OBLAMN27](https://doi.org/10.7937/K9/TCIA.2018.OBLAMN27) |
| CPTAC-LUAD | Lung, adenocarcinoma | 6 | [doi.org/10.7937/K9/TCIA.2018.PAT12TBS](https://doi.org/10.7937/K9/TCIA.2018.PAT12TBS) |

The results here are in part based upon data generated by the [TCGA Research Network](https://www.cancer.gov/tcga). Data used here were generated by the National Cancer Institute Clinical Proteomic Tumor Analysis Consortium (CPTAC).

## Please cite

If you use the tables, please cite the people who shared the data.

- **STOIC2021.** Revel MP, Boussouar S, de Margerie-Mellon C, et al. *Study of Thoracic CT in COVID-19: The STOIC Project.* Radiology 301(1), E361-E370 (2021). `https://doi.org/10.1148/radiol.2021210384`. STOIC2021 Training was accessed in December 2026 from `https://registry.opendata.aws/stoic2021-training`.
- **COVID-19-NY-SBU.** Saltz J, Saltz M, Prasanna P, et al. *Stony Brook University COVID-19 Positive Cases* [Data set]. The Cancer Imaging Archive (2021). `https://doi.org/10.7937/TCIA.BBAG-2923`
- **NSCLC-Radiomics.** Aerts HJWL, Wee L, Rios Velazquez E, et al. *Data From NSCLC-Radiomics* [Data set]. The Cancer Imaging Archive (2014). `https://doi.org/10.7937/K9/TCIA.2015.PF0M9REI`. Paper: Aerts HJWL, Velazquez ER, Leijenaar RTH, et al. *Decoding tumour phenotype by noninvasive imaging using a quantitative radiomics approach.* Nature Communications 5, 4006 (2014). `https://doi.org/10.1038/ncomms5006`
- **NSCLC Radiogenomics.** Bakr S, Gevaert O, Echegaray S, et al. *Data for NSCLC Radiogenomics* [Data set]. The Cancer Imaging Archive (2017). `https://doi.org/10.7937/K9/TCIA.2017.7hs46erv`. Paper: Bakr S, Gevaert O, Echegaray S, et al. *A radiogenomic dataset of non-small cell lung cancer.* Scientific Data 5, 180202 (2018). `https://doi.org/10.1038/sdata.2018.202`
- **ACRIN 6668.** Kinahan P, Muzi M, Bialecki B, Herman B, Coombs L. *Data from the ACRIN 6668 Trial NSCLC-FDG-PET* [Data set]. The Cancer Imaging Archive (2019). `https://doi.org/10.7937/tcia.2019.30ilqfcl`. Paper: Machtay M, Duan F, Siegel BA, et al. *Prediction of survival by [18F]fluorodeoxyglucose positron emission tomography in patients with locally advanced non-small-cell lung cancer undergoing definitive chemoradiation therapy: results of the ACRIN 6668/RTOG 0235 trial.* Journal of Clinical Oncology 31(30), 3823-3830 (2013). `https://doi.org/10.1200/JCO.2012.47.5947`
- **TCGA and CPTAC.** Please cite each collection by its number in [the list above](#the-mixed-cancers). The biggest one: Akin O, Elnajjar P, Heller M, et al. *The Cancer Genome Atlas Kidney Renal Clear Cell Carcinoma Collection (TCGA-KIRC)* [Data set]. The Cancer Imaging Archive (2016). `https://doi.org/10.7937/K9/TCIA.2016.V6PBVTDR`
- **NLST.** National Lung Screening Trial Research Team. *Data from the National Lung Screening Trial (NLST)* [Data set]. The Cancer Imaging Archive (2013). `https://doi.org/10.7937/TCIA.HMQ8-J677`
- **TotalSegmentator tables.** Thiriveedhi VK, Krishnaswamy D, Clunie D, Fedorov A. *TotalSegmentator segmentations and radiomics features for NCI Imaging Data Commons CT images* [Data set]. Zenodo (2024). `https://doi.org/10.5281/zenodo.8347011`
- **TotalSegmentator.** Wasserthal J, Breit HC, Meyer MT, et al. *TotalSegmentator: Robust Segmentation of 104 Anatomic Structures in CT Images.* Radiology: Artificial Intelligence 5(5), e230024 (2023). `https://doi.org/10.1148/ryai.230024`
- **PyRadiomics.** van Griethuysen JJM, Fedorov A, Parmar C, et al. *Computational Radiomics System to Decode the Radiographic Phenotype.* Cancer Research 77(21), e104-e107 (2017). `https://doi.org/10.1158/0008-5472.CAN-17-0339`
- **NCI Imaging Data Commons.** Fedorov A, Longabaugh WJR, Pot D, et al. *NCI Imaging Data Commons.* Cancer Research 81(16), 4188-4193 (2021). `https://doi.org/10.1158/0008-5472.CAN-21-0950`
- **CT-RATE.** Hamamci IE, Er S, Wang C, et al. *Generalist foundation models from a multimodal dataset for 3D computed tomography.* Nature Biomedical Engineering 10(8), 1610-1628 (2026). `https://doi.org/10.1038/s41551-025-01599-y`
- **OSIC.** Open Source Imaging Consortium. *OSIC Pulmonary Fibrosis Progression.* Kaggle (2020).

## Privacy

There are no names, images or other private health data here. The person and series numbers are the public ones that the data owners gave. For Istanbul and for the fibrosis scans I share only totals and averages, never a single person.
