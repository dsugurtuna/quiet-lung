# The rules, and what came out

Before each exam I wrote a note. It had the question, the measure, the people and the limit. I locked the note with a hash. Then I opened the exam once and wrote down what came out.

This page lists those exams, the failed ones too. About half of them failed.

How to read it:

- **Held** means the result passed the limit. **Failed** means it did not. A near miss is a miss.
- z and t say how far a result is from luck. Luck alone rarely gets past 2.
- The numbers in brackets are the range the true value can sit in. It is a 97.5% range, and a 95% range in notes 10, 30, 31 and 32.
- "Istanbul" is the CT-RATE data and "fibrosis scans" is the OSIC data. I may not share either of them, so this repo cannot repeat those rows. You can ask for the data yourself. The links are in [DATA_SOURCES.md](../DATA_SOURCES.md).

I write my notes in Turkish. The four notes behind the patchiness results on the front page are in [turkish](turkish), exactly as I locked them. You can check that nobody touched them:

```bash
cd rules/turkish
shasum -a 256 -c SHA256.txt
```

The other notes also hold things about data and work that are not public. So here I give their question, their limit and their result.

All of this happened in December 2026, often on the same day. The lock shows that the rule came first. Nobody outside kept the time, so this is not a public preregistration.

## Patchiness

The measure is always the same one. I fixed it on the open half of the French and Istanbul data.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 33 | France: does it go with a breathing machine or death? | 518 | z over 2.0 | 3.9 | Held |
| 33 | New York: the same question | 175 | z over 1.64 | 3.4 | Held |
| 33 | Istanbul: does it say who will have a scar in a later report? | 251 | z over 2.0 | 0.8 | Failed |
| 33 | Fibrosis scans: does it say who loses breath faster in a year? | 164 | t under -1.96 | -1.91 | Failed |
| 34 | Istanbul: do the spots grow in the next 3 to 30 days? | 330 | t over 2.0 | 0.35 | Failed |
| 34 | Istanbul: do new spots come after a clean report? | 316 | t over 2.33 | 1.40 | Failed |
| 34 | Istanbul: does the first scan show where tomorrow's spots will be? | 265 | t over 2.5 alone, and over 2.0 on top of what is already there | 5.22 alone, 1.79 on top | Failed |
| 36 | Netherlands, lung cancer: does it go with earlier death? | 418 | z over 2.0 | 3.5 | Held |
| 36 | The same, with the whole spread of densities held equal | 418 | z over 1.64 | 3.2 | Held |
| 36 | The same, with emphysema held equal | 418 | z over 1.64 | 3.8 | Held |
| 38 | US, lung cancer, two groups together | 368 | z over 1.64, both in the same direction | 3.5 | Held |
| 38 | The same, only in the lung without the tumour | 366 | z over 1.64 | 3.1 | Held |
| 39 | US: whose lung shrinks and hardens after radiation? | 87 | t over 1.96 | 0.49 | Failed |
| 41 | US, mixed cancers: does it go with earlier death? | 313 | z over 1.64 | 3.7 | Held |

Note 33 had four parts and two main ones, France and Istanbul. One held and one failed. By my own rule the verdict of that note is "half".

I ran one more exam with another measure, the traces of old healed disease on the first scan. I asked if they say how much of a spot will stay (note 35, 397 people never seen before). The limit was t over 2.0 and it got 0.92. Failed.

## Unusual lungs

JEPA is a popular way to train models. You hide a part of a picture and the model guesses it from the rest. I borrowed the idea and turned it around. How badly does the guess fail? A high score means that a healthy looking lung does not look the way I would expect. Note 41 is about this score. The mixed cancers above were its side question.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 41 | US, cancer: does an unusual lung go with earlier death, with patchiness held equal? | 681 | z over 1.96, and two of the three groups in the same direction | 2.8 | Held |
| 41 | Does it stay when I try to break it? | 681 | z over 1 in every try | 0.84 when I look only at the lung without the tumour (363 people) | Failed |
| 41 | Is the guess needed at all? | 681 | the same numbers without the guess stay under 1.96 | They got 2.6 | Failed |

So there may be something in it, but it does not stand yet. JEPA itself did not work. I also trained a small JEPA model, and what it learned said nothing about death (z -1.1). I did not try a large one that is already trained.

## The shake

The heart pushes the lung. A stiff lung should move less.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 5 | Does the worse lung shake less than the other one? | 200 with one worse lung, 380 with two alike | whole range under 1 | 1.16 times (0.94 to 1.43) | Failed |
| 5 | Does the shake say which lung will shrink in two years? | 1,499 | low end over 0 | 0.04 (-0.02 to 0.10) | Failed |
| 6 | The flat picture before a CT is a second breath. Does the worse lung move less between the two? | 150 worse, 303 alike | high end under 0 | It moves 14% more. 0.127 (-0.016 to 0.238) | Failed |
| 6 | Does that movement say which lung will shrink? | 2,252 | low end over 0 | 0.004 (-0.035 to 0.045) | Failed |

The shake itself is real. In the group with two alike lungs it is 0.19 on the left and 0.16 on the right. With the heart of another person it is zero.

I think I know why it failed. The heart does not push with a fixed force. It pushes a fixed distance. Tissue next to it has to follow, soft or stiff.

## The pulse

The lung gets a little darker and brighter with every heartbeat.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 7 | Is there a pulse? | 4,982 | both lungs under 0, and close to nothing in muscle, in fat and with another person's heart | -0.56 HU per mm on the right, -0.45 on the left. With another heart 0.02 and 0.01 | Held |
| 8 | Is it there in Istanbul, on another brand of scanner? | 202 | the same idea | -0.53 and -0.50 | Held |
| 9 | Is it there in people I have never seen? | 3,001 | 5 times the background | 14 times | Held |
| 9 | Is it weaker in emphysema? | 3,001 | the worst 5% under the mild half | 0.64 times (0.55 to 0.72) | Held |
| 9 | Does the curve turn around when the table runs the other way? | 3,001 | opposite signs | +35 and -50 degrees | Held |
| 7 | Is it weaker in the worse lung of the same person? | 493 | whole range under 1 | 0.76 times (0.63 to 0.90) | Held |
| 16 | And in the later scans of the same people? | 385 | whole range under 1 | 0.84 times (0.72 to 0.96) | Held |
| 16 | And more than 4 cm away from the heart? | 385 | whole range under 1 | 0.80 times (0.68 to 0.93) | Held |
| 15 | Is it there on other scanners? | 665 | over the background, and nothing in muscle | There is a wave, but the muscle check went over my limit | Failed |
| 15 | Is it weaker in emphysema on other scanners? | 1,855 | link under 0, and the worst tenth under the mild half | link -0.08 (-0.13 to -0.02), worst tenth 0.88 times (0.71 to 1.06) | Failed |
| 7 | Does it say which lung will shrink in two years? | 311 | whole range under 1 | 1.08 times (0.93 to 1.25) | Failed |
| 9 | Does it say whose emphysema will grow in two years? | 509 smokers | high end under 0 | -0.02 (-0.12 to 0.08) | Failed |
| 11 | Does it go with cancer over seven years? | 4,903 | whole range over 1 | 1.09 times (0.85 to 1.39) | Failed |
| 11 | Does it go with leaving the study early? Most of those people died | 4,903 | whole range over 1 | 1.10 times (0.93 to 1.30) | Failed |
| 17 | Is it weaker in the lung where cancer will come 1 to 7 years later? | 128 | whole range under 1 | 1.11 times (0.78 to 1.60) | Failed |
| 12 | Istanbul, disease on one side only: is the sick side weaker? | 89 | whole range under 1 | 0.92 times (0.67 to 1.24) | Failed |
| 10 | Is it different in lungs with clear scars? | 10 | range without 1 | 1.22 times (0.87 to 1.52) | No difference shown |
| 14 | Does an uneven heartbeat on the CT go with leaving the study early? | 1,856 | whole range over 1 | 1.08 times (0.96 to 1.22) | Failed |

I also removed the lung from the picture and asked what the rest of the chest knows about the future (note 13, about 4,900 people). It did not know more than the lung. But it added something about who leaves the study early: the score went from 0.611 to 0.645 (gain 0.004 to 0.061). That held. It is not new. Muscle and fat on these same American scans are already published ([Xu et al., 2023](https://doi.org/10.1148/radiol.222937)).

## The trap

A model looks at the first scan. The change is also counted from the first scan. So the breath of that day sits in both.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 18 | Does the model look clever when the change starts at the first scan? | 5,065 | low end over 55% | 63.8% right (60.3 to 67.4) | Held |
| 18 | Does that go away when the change starts at the second scan? | 5,065 | high end under 55% | 51.3% right (47.6 to 54.7) | Held |
| 18 | Is less than half of the two year change real? | 5,065 | high end under 50% | 21% (15 to 27) | Held |
| 18 | Does the first scan know the later change at all? | 5,065 | low end over 0 | -0.02 (-0.05 to 0.01) | Failed |
| 19 | Does a model with 700 measures fall into the same trap? Change between the two lungs | 1,785 | first over 0.10, then under 0.10 | 0.21 (0.16 to 0.27), then -0.02 (-0.08 to 0.04) | Held |
| 19 | The same, for the size of both lungs together | 1,785 | first over 0.30, then under 0.10 | 0.45 (0.40 to 0.50), then 0.06 (0.00 to 0.12) | Failed |
| 19 | Do the 700 measures know how much heavier the lungs get in the next year? | 1,785 | low end over 0 | 0.06 (-0.01 to 0.12) | Failed |

The one line rule on the front page came later. I made it so that everybody can see the trap without a model. It gives 14% real change, and the locked exam gave 21%. The two use different people and the ranges overlap.

## The breath

The organs around the lung change shape when you breathe.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 20 | How much of the change in lung size do the heart and its lung artery explain? | 1,785 | low end over 50% | 66% (63 to 70) | Held |
| 20 | And all organs outside the lung? | 1,785 | low end over 60% | 81% (79 to 83) | Held |
| 20 | And bones, which do not breathe? | 1,785 | high end under 20% | 9% (5 to 12) | Held |
| 20 | Does the trap get weaker when I take the breath out? | 1,785 | falls by 0.10 or more | 0.43 to 0.27, down 0.16 (0.10 to 0.21) | Held |
| 20 | Is the change that stays more real? | 1,785 | low end over 0 | 6 points more (-6 to 17) | Failed |
| 21 | Two scans on the same day: does the heart see the smaller breath? | 65 | low end over 50% | 69% (60 to 76), right side of zero in 95% | Held |
| 25 | Istanbul, taught again there | 2,626 | low end over 30% | 60% (56 to 63) | Held |
| 25 | Istanbul, in lungs with clear scars | 33 | low end over 20% | 58% (19.9 to 77) | Failed |
| 26 | Fluid makes the lung smaller. Does the heart see that this is not the breath? | 499 | takes less than 50% of the loss for breath | It takes 77% (53 to 98) for breath | Failed |

The last row matters if you want to use the tool. When there is fluid around the lung, the heart gets fooled.

The front page shows the open version in [`breath/`](../breath). It learned from 3,132 people and was tested on 2,088 others. The locked exam came first, with 2,911 and 1,785 people. Both give 66%.

## Is the loss real?

This is where I wanted to go: take the breath out and see the real loss.

| No. | Question | People | Limit | Result | |
| --- | --- | --- | --- | --- | --- |
| 22 | A radiologist noted collapse or scars. Does the lung still shrink without the breath? | 123 events, 527 people | high end under 0 | -0.7% (-1.9 to 0.5) and -0.1% (-0.6 to 0.5) | Failed |
| 23 | And in lungs with clear scars? | 27 | high end under 0 | -1.8% (-4.6 to 0.7) | Failed |
| 24 | Do the ones that look worse over time also shrink more? | 27 | high end under 0 | link -0.17 (-0.50 to 0.27) | Failed |
| 25 | Istanbul, lungs with clear scars: is there a yearly loss without the breath? | 26 | high end under 0 | Not different from zero | Failed |
| 30 | Fluid came or went: how many people do I need to see the loss, when I ask all organs? | 255 | 1.5 times fewer, at the low end | 31 in place of 123, so 3.9 times fewer (2.6 to 7.3) | Held |
| 31 | Clear scars, one scan: how much of the loss do the organs take for breath? | 48 | high end under 50% | 11% (-44 to 38) | Held |
| 32 | A collapsed lobe, one scan: is it easier to see when I ask the other lung and the organs? | 35 | better than lung size alone | 0.96 against 0.75, where 0.5 is a coin | Held |
| 32 | People with one very small lobe: how much of the loss do the organs take for breath? | 214 | high end under 50% | 2% (-21 to 23) | Held |
| 32 | The same, without the people who have fluid | 91 | high end under 50% | 59% (42 to 74) | Failed |
| 27, 28 | Scarred lungs had a windpipe 18% wider. Does the stiff lung pull on it? | 33, and 16 for the neck | the chest part wider, not the neck part | The neck part was wide too, so the lung is not pulling | Failed |
| 29 | Does the loss fit the weight of the lung better without the breath? | 143 | high end under 0 | Right direction, not clear of zero | Failed |

I left the tool behind notes 30 to 32 out of this repo, because it learned from the Istanbul scans.

An AI model looked at the images and picked the lungs with clear scars in notes 10, 23 to 25, 27, 28 and 31. I locked its picks before I computed any result. No radiologist checked them.

## Ideas that died before an exam

I looked at these on the open part of the data. None of them was worth an exam.

- The shake of the aorta. A stiff vessel should move less. Its wall does move with the heart, by about 0.14 mm. It did not go with leaving the study early (1.00 times, 0.88 to 1.14).
- The brightness of the blood, which shows anaemia. 0.93 times (0.82 to 1.05).
- The place of the heart between the two lungs, like a scale. It said nothing about next year.
- The time the pulse needs to arrive. I could measure it to a few milliseconds. It said nothing.
- People who cannot hold their breath for 20 seconds. I found no sign of it in 239 people.
