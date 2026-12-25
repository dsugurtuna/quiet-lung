# The Quiet Part of the Lung

[![tests](https://github.com/dsugurtuna/quiet-lung/actions/workflows/tests.yml/badge.svg)](https://github.com/dsugurtuna/quiet-lung/actions/workflows/tests.yml)

A lung CT report talks about the sick part. I measured the rest, the part that looks healthy. In some people it is even. In others it is patchy. You cannot see it by eye.

**People with patchy lungs did worse.** I fixed the measure on other people first and never changed it. Then it held in six groups: two with Covid, three with lung cancer, one with mixed cancers. The effect is small. It says something about groups, not about one person.

![Two pairs of lungs that look the same. In one pair the healthy tissue is even, in the other it is patchy](figures/two_lungs.png)

[One page version](https://huggingface.co/spaces/dsugurtuna/quiet-lung) | [Tables](https://huggingface.co/datasets/dsugurtuna/quiet-lung) | [Paper, not reviewed yet](paper/paper.pdf) | [Every exam, the failed ones too](rules/README.md)

## The measure

1. Mark everything dense: pneumonia, tumours, scars.
2. Stay 16 mm away from all of it. What is left looks healthy.
3. Take out what the place in the lung and the vessels explain.
4. Patchiness is the spread (standard deviation) of what is left.

An even lung scores about 11 HU and a patchy lung about 17 HU. HU is the brightness scale of CT, where air is -1000 and water is 0. A gap of 6 does not show on the screen.

## The result

| Group | People | Bad outcome | One step more patchiness | z | My limit |
| --- | --- | --- | --- | --- | --- |
| France, Covid | 518 | 106 | 1.88 times the odds (1.37 to 2.57) | 3.9 | 2.0 |
| New York, Covid | 175 | 32 | 2.67 times the odds (1.51 to 4.71) | 3.4 | 1.64 |
| Netherlands, lung cancer | 418 | 370 | 1.28 times the death rate (1.12 to 1.47) | 3.5 | 2.0 |
| US, lung cancer, surgery | 187 | 56 | 1.48 times the death rate (1.02 to 2.14) | 2.1 | see below |
| US, lung cancer, radiation | 181 | 138 | 1.40 times the death rate (1.11 to 1.76) | 2.9 | see below |
| US, mixed cancers | 313 | 117 | 1.64 times the death rate (1.26 to 2.12) | 3.7 | 1.64 |

- **Bad outcome** is a breathing machine or death in Covid, and death in cancer.
- **One step** is one standard deviation. The brackets are the 95% range.
- **Held equal:** age, sex, lung size and dense tissue. In cancer the stage too. In the mixed group I compare a person only with people who have the same kind of cancer. With nothing held equal all six groups still point the same way (1.14 to 2.26 times).
- **z** says how far a result is from luck. Luck alone rarely gets past 2. I wrote each limit down before I looked. The two US lung cancer groups had one limit together, 1.64, and got 3.5.

![One step more patchiness and the risk in six groups](figures/exams.png)

Then I tried to break it:

- **It is not the tumour.** In lung cancer I measured only the lung without the tumour. It held: 1.27 times (1.14 to 1.42).
- **It is not only emphysema.** With emphysema held equal: 1.40 times (1.25 to 1.58) in the four cancer groups. In the two US lung cancer groups it fell from 1.42 to 1.31 times (1.05 to 1.63), so a part of the signal there can be emphysema.
- **It is not only the scanner.** The US exams held scanner noise and the step between slices equal from the start. Later I held them equal in the other three groups too. It stayed: 1.89 times in France, 2.95 times in New York and 1.26 times in the Netherlands (z 3.8, 3.3 and 2.8). In US lung cancer I also compared only people from the same scanner model: 1.29 to 1.48 times (z 2.5 to 3.4), depending on how I rank them.
- **One check nearly broke it.** In US lung cancer I held emphysema and 14 more measures of the body and the scan equal, all at once, such as muscle, fat and contrast. It fell to 1.27 times and z 1.9.
- **It is not only lung cancer.** 250 people in the mixed group had another cancer: 1.55 times (1.16 to 2.06). But ovary and kidney carry most of that. In the other 128 people I saw almost nothing: 1.09 times (0.68 to 1.76).

It is strongest in the first year: 1.61 times (1.37 to 1.90) in the four cancer groups.

## How good is it?

Real, but small. Take two people with cancer. Who dies first? A coin is right 50% of the time.

| Group | Patchiness alone | Age, stage and the rest | All together |
| --- | --- | --- | --- |
| Netherlands, lung cancer | 52% | 58.2% | 59.0% |
| US, lung cancer, surgery | 61% | 66.1% | 67.2% |
| US, lung cancer, radiation | 57% | 58.5% | 60.9% |
| US, mixed cancers | 60% | 67.5% | 69.1% |

Simple rivals know something too. Same people and same model, one measure at a time, the four cancer groups together:

| One step more of | Death rate | z |
| --- | --- | --- |
| Patchiness | 1.37 times (1.24 to 1.52) | 6.0 |
| Spread of density divided by its middle value | 1.30 times (1.16 to 1.46) | 4.5 |
| Spread of density, nothing taken out | 1.22 times (1.11 to 1.35) | 4.0 |
| Middle (median) density | 0.80 times (0.69 to 0.94) | -2.7 |
| Share of emphysema | 1.14 times (1.02 to 1.28) | 2.3 |

## What it does not say

I started with another question. Two people get their first CT and the scans look alike. Years later one lung is stiff and small. What did the first scan say? I did not find that.

Patchiness does not know what the lung will do next. I asked six locked questions about that and all six failed. These are five of them:

| Question | People | Result | My limit |
| --- | --- | --- | --- |
| Who will have a scar in a later report? | 251, Istanbul | z 0.8 | 2.0 |
| Whose spots will grow? | 330, Istanbul | t 0.35 | 2.0 |
| Who gets spots after a clean scan? | 316, Istanbul | t 1.40 | 2.33 |
| Who loses breath faster in lung fibrosis? | 164 | t -1.91 | -1.96 |
| Whose lung shrinks after radiation? | 87 | t 0.49 | 1.96 |

So it may say how much a person can take, and not where the disease goes. That is my guess. I do not know what the patches are.

## Smaller findings

I found three other things on the way. [The pictures and the details are here](docs/smaller-findings.md).

- **The heart knows how deep the breath was.** Its shape explains 66% of the change in lung size over two years (2,088 people). The code is in `breath/`.
- **The lung has a pulse on a plain CT.** When the heart gets 1 mm wider, the lung gets about 0.5 HU darker (4,982 people).
- **The first scan seems to know the future, and it is a trap.** A one line rule names the lung that will shrink 62% of the time. Count the change from the second scan and it is right 50% of the time (5,226 people).

## What was already known

Looking at the healthy part is not my idea. Measuring how uneven it is was not my idea either.

- [John et al., 2025](https://doi.org/10.1016/j.acra.2025.08.016) measured it in 520 people from a US study of smokers. More uneven tissue went with worse breathing and a faster loss of breath.
- [John et al., 2024](https://doi.org/10.1016/j.acra.2023.08.046) saw the opposite in 20 people with lung fibrosis. In my own fibrosis data lung size explains that. Big lungs look patchier, and in fibrosis a big lung is a good sign. So do not carry my result over to fibrosis.
- [Harmouche et al., 2019](https://doi.org/10.1016/j.chest.2019.05.020) marked tissue that looks normal but is too dense, in 9,038 people. The quarter with the most had a 56% higher risk of death than the quarter with the least.
- [Yan et al., 2025](https://doi.org/10.1186/s13014-025-02583-1) used the lung outside the tumour in 661 people with lung cancer. They use 8 numbers and predict better than my one number.
- [Tan et al., 2020](https://doi.org/10.1038/s41598-020-76141-y) measured the lung outside the pneumonia in Covid. [AlDalilah et al., 2022](https://doi.org/10.1259/bjr.20210957) measured the texture of the whole lung in fibrosis.
- [Verleden et al., 2020](https://doi.org/10.1016/S2213-2600%2819%2930356-X) looked at removed lungs with fibrosis. Even the parts with the least damage had lost 57% of their smallest airways.

I could only read the abstracts of John and Harmouche.

What I add is a test that could fail: one simple number, fixed before I opened any cancer group, then used there with no change. I did not find a study that did this. That does not mean there is none.

## Limits

- The locks live in my own files. Nobody else kept the time. So these are locked rules, not a public preregistration.
- I picked the measure out of 108 versions, on 529 people with Covid in France and 245 people in Istanbul. They are not in the results above.
- The first exam had two main parts, France and Istanbul. Istanbul failed. By my own rule that exam is half a success.
- The mixed group was a side question of a later note. The look at each kind of cancer came after the exam, and so did the simple rivals.
- It needs enough healthy looking tissue. In France 66 of 584 people had too little, in New York 31 of 206. They were sicker: 28 of the 66 and 10 of the 31 had a bad outcome. I put them back in, first all with the most even score, then all with the patchiest. It stayed over my limit each time. At its lowest it was 1.46 times in France (z 2.8) and 1.48 times in New York (z 1.7). That last range goes down to 0.94.
- Noise, thick slices and lung size change the number. Compare people inside one group, and hold lung size equal.
- I do not know who smoked in the Dutch group and in the mixed group. In the US surgery group I do. With smoking held equal it was 1.49 times there (1.01 to 2.21). For most of the mixed group I do not know how long after the diagnosis the scan was made.
- No radiologist took part. This is research. Do not use it for a patient.

## Run it

You need Python 3.12 or newer.

```bash
git clone https://github.com/dsugurtuna/quiet-lung
cd quiet-lung
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

```bash
python -m exams                    # all exams again from the open tables, 15 seconds
python -m patchiness path/to/scan  # score one CT: a DICOM folder, .nii.gz or .mha
pytest                             # the tests, about a minute
```

The Istanbul and fibrosis numbers are not in the tables, because I may not share that data. The scanner model, the 14 extra measures and smoking are not there either, so those three checks do not run again from here.

## What's in here

| Path | What it is |
| --- | --- |
| `patchiness/` | Scan in, score out |
| `breath/` | Reads the change in breath between two scans from the heart |
| `exams/` | Runs every exam again |
| `tables/` | The numbers of every person, with no names and no images. [What each column means](tables/README.md) |
| `rules/` | What I asked, my limit, and what came out |
| `figures/`, `docs/`, `paper/` | The pictures, the smaller findings and the draft of a short paper |
| `DATA_SOURCES.md` | Where the data comes from, its licences and how to credit it |

I wrote this code again for the repo, so that people can read it. On 2,215 people it gives the same scores as the code I used in the exams. I also checked it on raw files: 15 US scans came within 2% of the table and 12 French scans within 3.5%. The tables hold the numbers from the exams.

## Credits

The people in these scans gave their data to research. Thank you. If you use the tables, please cite the groups in [DATA_SOURCES.md](DATA_SOURCES.md).

AI coding tools, mostly Claude Code, wrote much of the code, as in my other projects.

The code is under the MIT licence. The tables keep the licence of their data. The French and Dutch ones are for non-commercial use only.

Ugur Tuna, Cambridge, December 2026
