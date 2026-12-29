# Ibn Ezra, *Ḥai ben Mekitz*: sample comparison of the opening (29-Dec-2026)

**The sample:** from שמעו חכמים to כי לרע ירוצו רגליהם, about 290 words, some 13% of the work.

| Witness | Leaves | File |
|---|---|---|
| Berlin, Ms. or. fol. 1233 (14th or 15th century) | 69v–70r | `sample\berlin.txt` |
| Vatican, Vat. ebr. 286 (mid to late 14th century) | 22v–23r | `sample\vatican.txt` |
| Goldberg, *Ḥefes Matmonim*, 1845, pp. 44–45 (Heidenheim's text, with readings from the print of 1736) | | `sample\goldberg-1845.txt` |

Read from the images by Claude in one pass; not checked by a second reader. Words that the scribes crossed out are left out. `sample\compare.py` counts the differences.

## Result

1. **Two forms of the text.** Berlin has a shorter form. The Vatican manuscript and the prints have words that Berlin lacks: ובית אבי ואחי ומשפחתי; ונשמתי; וארא; וחכמה תמיד תהגה; ערב; ידידים כי אם מורדים (Berlin: דודים אלה מדידים).
2. **The Vatican manuscript is a better witness of the longer form than the print of 1845.** Of the 37 places where Berlin and Goldberg differ, it goes with Berlin in 11, with Goldberg in 11, and has a mixed or own reading in 15.
   Most of the 11 are places where Goldberg looks damaged: שוב for סור, ומרמה for ומזמה, נבונים for נכוחים.
3. **The Vatican scribe made slips and crossed out many words:** נדרים for נרדים, אפתק for אעתק, הזמנים twice (for הזמנים … השנים), ואוטא for וחוטא, קרמים for חרמים.
4. **Berlin is clean, and Egers (1886) printed it faithfully** in this sample; the one difference seen is מריעים (Egers: מרעים).

## What it means for an edition

Berlin as the base text: few slips, and its images may be shown. The Vatican manuscript in the notes, for the longer readings. Do not mix the two forms into one text.
Which form is the author's own is an open question: a sample cannot answer it. Levin (1983) had both and more; his introduction should be read first.

## Doubtful readings in the Vatican sample

ובתי אבי (or ובית); הגורים; ככח לך (for בכסלך); להם ערב (for לחך ערב); ואל הרודים, beside a blot.
