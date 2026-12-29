# Abraham ibn Ezra, *Ḥai ben Mekitz*: Hebrew and English

A journey through the universe in Hebrew rhymed prose, 12th century, after an Arabic tale of Avicenna. Hebrew text with an English translation row by row.

**Read it:** <https://openseforim.org/hai-ben-mekitz/>

| Part | Content | State |
|---|---|---|
| 1 | The meeting with Ḥai | translated, reviewed, compared with Rosin |
| 2 | The city of the earth | translated, reviewed, compared with Rosin |
| 3 | The elements and the first four heavens | translated, reviewed, compared with Rosin |
| 4 | From Mars to the ninth sphere | translated, reviewed, compared with Rosin |
| 5 | The world of the angels | translated, reviewed, compared with Rosin |

- **Hebrew:** Berlin State Library, Ms. or. fol. 1233, leaves 69v–73r, copied from the images (Public Domain Mark). The scans in the reader are pages 139–144 of J. Egers's print of the same
  manuscript (Berlin, 1886). Readings of Vat. ebr. 286 are in `data/vatican-NN.json`.
- **English:** by Claude (Anthropic), directed and reviewed by Ezra Brand; made from the Hebrew and compared with David Rosin's German translation and commentary (Breslau, 1891).
- **Files:** `data/part-NN.rows.txt` (a Hebrew row, then its English), `data/part-NN.notes.json`. `py -3.13 -I scripts/extract_hebrew.py`, then `py -3.13 -I scripts/build_site.py`.
  The pages are built and published by GitHub Actions.
- **Licence:** CC BY-SA 4.0 for the text and the translation.
