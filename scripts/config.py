"""Settings of the Ḥai ben Mekitz reader, used by build_site.py (the names are explained in oskit.play)."""
SLUG = "hai-ben-mekitz"
TITLE_HE = "חי בן מקיץ"
BY_ID, BY_ANCHORS = None, {}
MS = "https://digital.staatsbibliothek-berlin.de/werkansicht?PPN=PPN859684350&PHYSID=PHYS_0144"
SCAN = "https://books.google.com/books?id=L0HkPgiRjp0C&pg=PA{}"        # Egers's print of 1886, made from the Berlin manuscript; our page images in docs/scans
SRC_LINK = (MS, "The Berlin manuscript, Ms. or. fol. 1233, at the Berlin State Library")
SCAN_TITLE = "page {page} of the print of 1886: show the scan"
PDF_OFFSET = 0
SKIP_EMPTY = True
PAGES, FIXES = {}, []            # the page starts are in data/part-NN.rows.txt
PARTS = {
    1: ("The meeting with Ḥai", "The narrator leaves home, meets an old man whom time has not touched, and is warned against his companions", (1, 1), (1, 1)),
    2: ("The city of the earth", "The three parts of the universe and the spring of life; man and the horns of Satan; the animals, the plants and the minerals", (1, 2), (1, 2)),
    3: ("The elements and the first four heavens", "Through water, air and fire to the spheres of the Moon, Mercury, Venus and the Sun", (1, 3), (1, 3)),
    4: ("From Mars to the ninth sphere", "The kingdoms of Mars, Jupiter, Saturn and the fixed stars, and the plain sphere that moves them all", (1, 4), (1, 4)),
    5: ("The world of the angels", "The angels and the souls, the One who cannot be seen, and the farewell to Ḥai", (1, 5), (1, 5)),
}
PLAN = ""                       # the line of oskit.play about the parts to come: none, the work is complete

BEFORE = """A man leaves his home and his family. In a field he meets an old man whom the years have not changed, Ḥai ben Mekitz, "Living, son of one who is awake". Ḥai warns
him against the companions who travel with him, and then leads him up through the whole universe: earth, water, air and fire, the planets with their peoples, the
angels, and God. Abraham ibn Ezra took the plan of this tale from an Arabic allegory of the philosopher Avicenna and told it again in the words of the Bible."""
ABOUT = """Abraham ibn Ezra (1089/1092–1164), poet, astronomer and commentator on the Bible, wrote this short tale in rhymed Hebrew prose, probably before 1140.
The Berlin manuscript says that he sent it as an epistle to Rabbi Samuel ibn Jāmiʿ."""
INDEX_BODY = f"""<h2>The language and the model</h2>
<ul>
<li><b>Ibn Ezra wrote this work in Hebrew.</b> Only the headings are in Arabic (in Hebrew letters): four rows at the beginning, the names of the
spheres, and the last words. They are by the medieval collector of his poems.</li>
<li><b>The model was Arabic:</b> <i>Ḥayy ibn Yaqẓān</i>, a short tale by Avicenna (Ibn Sina, died 1037). It is another work. Ibn Ezra did not translate it, but told it again with great freedom.</li>
</ul>
<h2>The Hebrew text</h2>
<ul>
<li><b>The Berlin manuscript.</b> The text is that of <a href="{MS}">Ms. or. fol. 1233</a> of the Berlin State Library (14th or 15th century, from Yemen), leaves 69v–73r, copied here from
its images.</li>
<li><b>The scans.</b> The scan panel shows a print of the same manuscript, which is easier to read: J. Egers, <i>Diwan des Abraham ibn Esra</i> (Berlin, 1886), pages 139–144, at
<a href="https://books.google.com/books?id=L0HkPgiRjp0C&pg=PA139">Google Books</a>. In a few words the manuscript differs from the print; the text here follows the manuscript.</li>
<li><b>The Vatican manuscript.</b> The notes with a small number give the more important readings of <a href="https://digi.vatlib.it/view/MSS_Vat.ebr.286/0060">Vat. ebr. 286</a> (mid to late
14th century), leaves 22v–28v. It has a longer form of the text, which the early prints also have. "The early prints" are those of Amsterdam 1733 and Constantinople 1736, by the readings
that Rosin gives, and Berlin 1845. The two forms are not mixed here.</li>
</ul>
<h2>The translation</h2>
<ul>
<li><b>A new translation.</b> It is by Claude (Anthropic), directed and reviewed by Ezra Brand, and was made from the Hebrew.</li>
<li><b>Older translations.</b> David Rosin gave the Hebrew with a rhymed German translation and a commentary in <i>Reime und Gedichte des Abraham Ibn Esra</i> (Breslau, 1891), at
<a href="https://books.google.com/books?id=Sk_NYf6OaLUC&pg=PA167">Google Books</a>. The English here was compared with his, and many of the notes on the allegory are from him; they name him.
Aaron W. Hughes published an English translation in <i>The Texture of the Divine</i> (Indiana University Press, 2004). It is in copyright and was not used.</li>
<li><b>Rows.</b> One row is a pair or a small group of rhymed clauses; a slanted stroke divides them. The division into rows is ours. The scribe's short sign for אלהים is written out. In the Arabic
headings a dot above a letter is shown as a geresh after it (ת׳).</li>
<li><b>English.</b> Natural and close, row for row; the rhyme is not kept.</li>
<li><b>Biblical phrases.</b> References in gray brackets identify them; each was checked against the verse. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Notes.</b> The mark ⚠ leads to a note on an uncertain rendering, a word play or the sense of the allegory.</li>
</ul>"""
WORK = {"schema": 1, "slug": SLUG, "order": 41, "kind": "translation", "title": "Abraham ibn Ezra, *Ḥai ben Mekitz*", "short_title": "*Ḥai ben Mekitz*",
        "doi": "10.5281/zenodo.25788382", "title_he": TITLE_HE, "author": "Abraham ibn Ezra (1089/1092–1164)", "source_lang": "Hebrew", "status_label": "Complete",
        "start": "part-01.html", "start_label": "The meeting with Ḥai",
        "summary": "A journey through the universe in rhymed prose, 12th century, after an Arabic tale of Avicenna: Hebrew with an English translation row by row.",
        "base_edition": {"label": "Berlin State Library, Ms. or. fol. 1233, leaves 69v–73r", "scan_url": MS},
        "method": "Row-aligned Hebrew and English; the Hebrew copied from the images of the manuscript.",
        "cite": "Abraham ibn Ezra, *Ḥai ben Mekitz*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/hai-ben-mekitz/", "repo": "https://github.com/openseforim/hai-ben-mekitz",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
SHORT = "Ibn Ezra, Ḥai ben Mekitz"
TITLE_HTML = "Abraham ibn Ezra, <i>Ḥai ben Mekitz</i>"
SUBTITLE = "A journey through the universe: Hebrew rhymed prose of the 12th century, with an English translation row by row"
BACKGROUND_BLURB = ""
ED_NOTE = "reading {n}"
ED_HEAD = "Readings of the Vatican manuscript"
PART_ABOUT = f"""{{n}} rows. The original is Hebrew, copied from the <a href="{MS}">Berlin manuscript</a>, Ms. or. fol. 1233; "p. 140" is the start of a page of the print of 1886, which was
made from the same manuscript, with its scan. The translation is new, made from the Hebrew and compared with David Rosin's German of 1891. A small number is the call of a note with a
reading of the Vatican manuscript. References in <span class="ref">[gray brackets]</span> are phrases of the Bible, each checked against the verse. <a class="warn" href="#notes">⚠</a>
marks an uncertain rendering, a word play or a note on the allegory."""
