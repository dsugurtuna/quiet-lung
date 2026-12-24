# The tables

One row is one person, unless I say something else. There are no names and no images here. The person numbers and the series numbers are the public ones, so you can find the scan behind each row.

Density is written in units of water. Air is 0 and water is 1. Multiply by 1,000 to get HU steps, so a patchiness of 0.014 is 14 HU.

I kept every digit on purpose. Rounding moves the results a little.

## Licences

| Table | Comes from | Licence |
| --- | --- | --- |
| `covid_france.csv` | STOIC2021 | CC BY-NC 4.0, no commercial use |
| `covid_new_york.csv` | COVID-19-NY-SBU | CC BY 4.0 |
| `cancer_netherlands.csv` | NSCLC-Radiomics | CC BY-NC 3.0, no commercial use |
| `cancer_us.csv`, group `surgery` | NSCLC Radiogenomics | CC BY 3.0 |
| `cancer_us.csv`, group `radiation` | ACRIN 6668 | CC BY 3.0 |
| `cancer_mixed.csv`, collections `TCGA-...` | The Cancer Genome Atlas | CC BY 3.0 |
| `cancer_mixed.csv`, collections `CPTAC-...` | Clinical Proteomic Tumor Analysis Consortium | CC BY 4.0 |
| `breath_people.csv`, `breath_scans.csv.gz`, `breath_exam.csv` | NLST and the public TotalSegmentator tables made from it | CC BY 4.0 |
| `heartbeat.csv` | NLST | CC BY 4.0 |
| `results.csv` | written by `python -m exams` | MIT |

If you use a table, please cite the people who shared the data. The names are in [DATA_SOURCES.md](../DATA_SOURCES.md).

## Columns that the five patient tables share

| Column | What it is |
| --- | --- |
| `person` | Public number of the person |
| `age`, `male` | Age in years. 1 is male, 0 is female |
| `patchiness` | The score. Empty when there is too little healthy looking tissue |
| `healthy_ml` | How much healthy looking tissue the score comes from |
| `lung_ml` | Size of both lungs |
| `mean_density` | Mean density of both lungs |
| `dense30_ml`, `dense40_ml`, `dense55_ml` | Dense tissue above 0.30, 0.40 and 0.55, in pieces larger than 0.3 ml |
| `dense30_mean` | Mean density of those pieces. Empty when they are under 2 ml together |
| `noise_soft` | Scanner noise in soft tissue, in HU |
| `noise_lung` | Scanner noise in healthy lung, in density |
| `slice_step_mm` | Distance between two slices |
| `healthy_density` | Middle (median) density of the healthy looking tissue |
| `plain_spread` | Spread of its density, with nothing taken out |
| `series` | Public number of the CT series. The French data has no such number |

## `covid_france.csv`, 1,203 people

| Column | What it is |
| --- | --- |
| `half` | `open` is the half I used to build the measure. `locked` is the half I opened once |
| `tube_in_windpipe` | 1 if the person already had a breathing tube on this scan. I leave these people out |
| `severe` | 1 if the person needed a breathing machine or died within a month |

The public French set has 2,000 people. 1,205 of them had a positive Covid test. I split those in two at random, with the same share of severe cases on both sides. Two scans could not be read, so 1,203 are left.

## `covid_new_york.csv`, 211 people

| Column | What it is |
| --- | --- |
| `tube_in_windpipe` | As above |
| `ventilated_or_died` | 1 if the person needed a breathing machine or died |

## `cancer_netherlands.csv`, 422 people

| Column | What it is |
| --- | --- |
| `t_stage`, `n_stage`, `stage`, `histology` | Stage and type of the cancer, as given |
| `tumour_ml`, `tumour_side` | Size and side of the tumour that doctors drew by hand |
| `emphysema_share` | Share of the healthy looking tissue with a density under 0.05 |
| `opposite_lung` | Patchiness of the lung without the tumour |
| `days`, `died` | Days until death or the last contact. 1 is dead, 0 is alive at the last contact |

## `cancer_us.csv`, 375 people

The same columns, and:

| Column | What it is |
| --- | --- |
| `group` | `surgery` or `radiation` |
| `t_stage_number`, `n_stage_number`, `t_stage_missing` | Stage as a number, for the surgery group |
| `veterans_hospital` | 1 if the scan comes from the veterans hospital, for the surgery group |
| `stage_3b`, `performance_status` | Stage IIIB or not, and fitness in daily life, for the radiation group |

## `cancer_mixed.csv`, 359 people

People with many kinds of cancer from two US programmes, with a chest CT and some follow up. They have `emphysema_share`, `days` and `died` as above. `patchiness` is empty for 10 people.

| Column | What it is |
| --- | --- |
| `collection` | Where the scan comes from, for example `TCGA-KIRC` |
| `cancer` | Kind of cancer. A person is only compared with people of the same kind. Collections with fewer than 5 deaths are `other` |
| `stage_number`, `stage_missing` | Stage 1 to 4, and 1 if it is not known |
| `left_out` | 1 for one person. The locked note also needed another measure, and that person did not have it |

I left out a scan when I knew that it was made more than 90 days after the diagnosis. For most scans I do not know the day. `days` counts from the diagnosis.

The exam takes the 313 people with a score, lungs of at least 1.5 litres and slices of 5 mm or less. The clinical numbers come from the public tables of the NCI Imaging Data Commons.

## The breath

`breath_people.csv` has 5,228 people. `part` is `learn` or `exam`. The model learned from the first ones and I tested it on the others.

`breath_scans.csv.gz` has one row for each scan, three yearly scans for each person.

| Column | What it is |
| --- | --- |
| `year` | 0, 1 or 2 |
| `scanner`, `kernel`, `slices` | Scanner model, picture filter and number of slices |
| `ct_series` | Public number of the CT series |
| `lung_ml`, `right_ml`, `left_ml` | Size of the lungs |
| `organ\|shape` | 11 shape numbers for each of 6 organs, 66 columns. The organs are the five parts of the heart and the pulmonary artery |

`breath_exam.csv` has the 2,088 test people. `real_change_percent` is how much the lungs changed in two years. `heart_reading_percent` is what the heart said.

## `heartbeat.csv`, 4,982 people

| Column | What it is |
| --- | --- |
| `table_mm_per_s` | Speed of the table |
| `pulse_per_min` | Pulse, read from the edge of the heart |
| `right_lung_xy` and so on | Change in heart width times change in brightness, summed over the slices |
| `right_lung_xx` and so on | Change in heart width squared, summed over the slices |

Add up all the `xy` of one tissue and divide by the sum of its `xx`. The answer is how many HU the tissue changes when the heart gets 1 mm wider.

## `results.csv`

What `python -m exams` prints, as a table. `ratio` is the odds or the rate of death for one step more patchiness.
