# Smaller findings

I did not start with patchiness. This page has the way there and three things I found on it. The main result is on the [front page](../README.md). Every exam with its limit is in [rules](../rules/README.md).

## How I got there

A CT is not one photo. It is a short film. The table slides through the scanner while the heart beats, and the heart shakes the lung. Radiologists see these marks as a flaw and try to remove them. I am a data scientist, not a radiologist. To me they are data.

My first idea was simple. A stiff lung should shake less. If I can measure the shake, I can feel how stiff a lung is without touching it.

I tried it on 2,000 people. The shake was real. With the heartbeat of another person it was gone. But the worse lung did not shake less, and the shake did not say which lung would shrink.

| I asked | The scan said |
| --- | --- |
| Does the worse lung shake less? | No. It shakes 1.16 times as much as the other one (0.94 to 1.43) |
| Does the shake say which lung will shrink? | No. The link is 0.04 (-0.02 to 0.10), 1,499 people |
| Does the pulse say which lung will shrink? | No. 1.08 times (0.93 to 1.25), 311 people |
| Once the breath is taken out, can I see scarred lungs shrink? | I could not show it. -1.8% (-4.6 to 0.7), 27 people. An AI model picked them by eye, not a radiologist |

So I turned it around. Most people measure the sick part of the lung. I covered the sick part and measured the rest. That became patchiness.

## 1. The heart knows how deep the breath was

This goes back to a question from [weigh-the-lung](https://github.com/dsugurtuna/weigh-the-lung). The lung looks smaller on the second scan. Did it shrink, or was the breath smaller?

The heart sits on the diaphragm. You breathe in, the diaphragm goes down, and the heart gets long and thin. So I asked the heart.

A small model gets only the shape of the heart and of the big artery that leaves it for the lungs. It never sees the lungs. It learned from 3,132 people. I tested it on 2,088 others.

![What the heart says against what the lungs show](../figures/breath.png)

- It explains 66% of the change in lung size over two years (63 to 70).
- When the lungs changed by more than 10%, it got the direction right in 96% of people.
- With the heart of somebody else it knew nothing.
- On 65 people with two scans on the same day it explains 69%. Taught again in Istanbul, 60%.

**Do not trust it when there is fluid around the lung.** There it takes 77% of the loss for a small breath (53 to 98). A stiff lung that pulls the diaphragm up may fool it too. I had too few such people to say how much.

To use it, make organ masks with [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) 1.5 first:

```bash
pip install TotalSegmentator==1.5.6
TotalSegmentator -i first.nii.gz -o first_masks
TotalSegmentator -i second.nii.gz -o second_masks
python -m breath first_masks second_masks
```

**Already known:** the heart moves when you breathe ([Koivumäki et al., 2017](https://doi.org/10.1080/0284186X.2017.1298836)). The depth of the breath is usually read from the lung itself ([Petersen et al., 2014](https://doi.org/10.1007/s00330-014-3261-3)). A [patent application from Canon](https://patents.justia.com/patent/20230196564) guesses it from the ribs, the breastbone, the spine and the diaphragm. I did not find anyone who reads it from the shape of the heart.

## 2. The lung has a pulse on a plain CT

Old, slow scanners take each slice at another moment of the heartbeat. So the beat stays in the picture. When the heart gets 1 mm wider, the right lung gets 0.56 HU darker and the left lung 0.45 HU. Muscle, fat and air hardly move.

![Change in brightness when the heart gets wider](../figures/heartbeat.png)

- I saw it in 4,982 Americans, and in 202 people in Istanbul on another brand of scanner.
- In the worse lung of the same person it was weaker: 0.76 times the other side (0.63 to 0.90).
- It did not say which lung would shrink.
- It needs an old, slow scanner. I do not expect to see it on a normal scan from a new one.

**Already known:** X-ray films and MRI can show the lung change with each heartbeat ([Fyles et al., 2023](https://doi.org/10.1186/s13244-023-01451-4), [Bier et al., 2018](https://doi.org/10.1002/nbm.4029)). Others work out blood flow from two CT scans at two depths of breath ([Castillo et al., 2021](https://doi.org/10.1002/mp.14792)). I did not find the heartbeat itself on a plain CT.

## 3. A trap: the first scan seems to know the future

Take a rule of one line. The lung that looks relatively big today will shrink more. I tried it on 5,226 people with three yearly scans, and looked at the fifth that changed most. The rule was right 62% of the time.

Then I counted the change from the second scan. Same people, same rule. It was right 50% of the time. A coin.

![The rule works from the first scan and fails from the second](../figures/trap.png)

Nothing about the people changed. If the right lung was a bit too full on the first day, it looks smaller the next time. Nobody got sick. By my count only 14% of the two year change between the two lungs is real (1 to 25). The rest comes and goes from scan to scan.

I fell into this one myself. An early model of mine named the right side 69% of the time. It had learned the breath of that day.

**Already known:** statistics has a name for it, regression to the mean ([Chiolero et al., 2013](https://doi.org/10.3389/fpubh.2013.00029)).

## What I take from it

- Do not throw away the healthy part of the scan. It has something to say.
- When a lung looks smaller, ask the heart first. Maybe the breath was smaller.
- When you predict change, do not count it from the scan your model has seen.

The breath and the pulse come from the US screening trial NLST, and the organ shapes from the public TotalSegmentator tables made from it. The side checks on the shake and the pulse come from my own runs and are not in the open tables.
