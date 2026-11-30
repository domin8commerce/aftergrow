"""Batch 13 (2026-11-30): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-11-30). make-hair-look-thicker and thin-hairline-styling are at their cap, so the haircut and hairstyle boards
draw on how-fast-does-hair-grow (shaving myth, why scalp hair gets long), sun-protection-hair-scalp (a hat first)
and simple-hair-care-routine (comb straight hair once it's partly dry, hook bank). Then dry scalp in season:
the wrong conditioner or scalp oil can cause flakes (why-scalp-care-matters), products that strip the scalp's oils (scalp-serum-for-dry-scalp).
Then head spa season: wet or dry scalp for a serum (how-to-use-a-scalp-serum, first pin on that page).
U05 is a fresh variant of winner H02 (666 impressions, 3 saves, 2026-11-30 Learn step), same page and board,
new keyword, layout, field and hook. U10 is the biotin hook in a new design and keyword.
Every fact is on the linked page.
Usage: python3 -I batch13.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, DRY, STYLE, CUTS, HC, PRD, ING_P

GROW = J + "how-fast-does-hair-grow"
SUN = J + "sun-protection-hair-scalp"
SRC = J + "simple-hair-care-routine"
WSC = J + "why-scalp-care-matters"
DSS = J + "scalp-serum-for-dry-scalp"
HTU = J + "how-to-use-a-scalp-serum"
SUP = J + "scalp-serum-or-hair-supplement"

PINS = [
    dict(id="U01", slug="shaving-hair-grow-back-thicker-myth", field="white", arch="split", h_size=100, band_h=470,
         split_top=150, marks=False, headline="Shave it and<br>it grows back<br>thicker?",
         left=("Myth", ["It grows back<br>faster or<br>thicker"]),
         right=("Fact", ["No change in<br>how fast it<br>grows back"]),
         item_size=54, foot="It can look thicker at first (Cleveland Clinic)."),
    dict(id="U02", slug="why-scalp-hair-gets-long-brows-dont", field="porcelain", arch="bignum", h_size=100,
         headline="Why scalp hair<br>gets long and<br>brows don’t", big="6 years", big_label="a scalp hair can grow for up to.",
         bars=[("Scalp hair", 82, "Up to 6 years or longer"), ("Brows and lashes", 14, "Around one month")],
         lines=["Then it falls out and a new one grows.", "Sources: DermNet, MedlinePlus."]),
    dict(id="U03", slug="thin-hair-in-the-sun-hat-first", field="butter", arch="checklist", h_size=110,
         headline="Thin hair<br>in the sun?",
         items=["A hat is probably the<br>best scalp protection.", "Sunscreen on dry hair,<br>wherever it parts.",
                "And all around<br>the hairline."],
         note="Source: Skin Cancer Foundation."),
    dict(id="U04", slug="comb-straight-hair-once-partly-dry", field="white", arch="swap", h_size=116,
         headline="Comb it<br>later.", band_h=470, list_top=250,
         rows=[("Brushing straight hair wet", "Let it dry partway first"),
               ("Any brush or comb", "A wide-tooth comb"),
               ("Starting at the roots", "Start at the ends")]),
    dict(id="U06", slug="flakes-wrong-conditioner-or-scalp-oil", field="white", arch="contrast", h_size=104,
         headline="Flakes from<br>your products?",
         defs=[("Can cause flakes", "The wrong conditioner,<br>oil or scalp moisturizer"),
               ("For", "your hair type"),
               ("Also", "Not shampooing<br>often enough")],
         tip="Source: AAD."),
    dict(id="U08", slug="dry-scalp-check-your-products", field="porcelain", arch="checklist", h_size=104,
         headline="Dry scalp?<br>Check your<br>products.",
         items=["Some hair products<br>strip the scalp’s oils.", "Choose fragrance-free.",
                "Read the ingredient list."],
         note="Leave-in conditioner goes on hair only (AAD)."),
    dict(id="U09", slug="scalp-serum-wet-or-dry-hair", field="porcelain", arch="split", h_size=100, band_h=470,
         split_top=150, marks=False, headline="Scalp serum:<br>wet or dry<br>hair?",
         left=("Your product", ["Follow its label:<br>wet, damp<br>or dry"]),
         right=("Aftergrow", ["A few drops<br>on a clean,<br>dry scalp"]),
         item_size=54, foot="Your own label comes first."),
    dict(id="U05", slug="fragrance-free-scalp-serum-6-things", field="butter", arch="grid4", h_size=104,
         headline="What’s in a<br>fragrance-free<br>scalp serum?", label_size=54, cell_h=300, grid_top=96,
         cells=[dict(label="5 peptides", sub="Condition the scalp."),
                dict(label="6 plant extracts", sub="Rosemary, eucalyptus and more."),
                dict(label="Water-based", sub="A lightweight formula."),
                dict(label="No added fragrance", sub="Nothing added<br>just for scent.")],
         foot="Free from parabens, sulfates and silicones. Contains soy and wheat."),
    dict(id="U10", slug="biotin-before-a-blood-test", field="white", arch="checklist", h_size=104,
         headline="Biotin and a<br>blood test?",
         items=["Check your label for<br>biotin (vitamin B7).", "Above the recommended<br>intake, it can cause<br>false results.",
                "Tell whoever orders<br>the test."],
         note="Sources: FDA, MedlinePlus."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("U01", PINS[0]["slug"], CUTS, "Haircuts for thin hair: does shaving make hair grow back thicker?",
     "Haircuts for thin hair come with myths. Cleveland Clinic says shaving doesn’t affect how quickly hair grows back. It can look thicker or darker at first, because you see the thicker bases of the hairs, then it returns to its original texture. Read more.",
     L(GROW, "haircuts", "U01"), "Split card: the myth that shaved hair grows back faster or thicker, and the fact that shaving doesn’t change how fast it grows back; it can look thicker at first."),
    ("U02", PINS[1]["slug"], STYLE, "Hairstyles for long thin hair: why each hair stops at a certain length",
     "Hairstyles for long, thin hair: length depends on the growth phase. DermNet says scalp hair grows for up to 6 years or longer, while eyebrows and lashes grow for around one month. Then each hair falls out and a new one grows in (MedlinePlus). Read more.",
     L(GROW, "hairstyles", "U02"), "Big number card: a scalp hair can grow for up to 6 years or longer; brows and lashes grow for around one month; then the hair falls out and a new one grows."),
    ("U03", PINS[2]["slug"], STYLE, "Hairstyles for thin hair in the sun: a hat first, then your part",
     "Hairstyles for thin hair leave more scalp in the sun. A Skin Cancer Foundation dermatologist says a hat is probably the best scalp protection, and sunscreen goes on dry hair wherever it parts and all around the hairline. Read more.",
     L(SUN, "hairstyles", "U03"), "Checklist for thin hair in the sun: a hat is probably the best scalp protection, sunscreen on dry hair wherever it parts, and all around the hairline."),
    ("U04", PINS[3]["slug"], STYLE, "Hairstyles for thin hair start at the comb: let straight hair dry partway",
     "Hairstyles for thin hair start with how you comb. The AAD says let straight hair dry partway before a wide-tooth comb, and start at the ends. Thick, curly hair is different: comb it in the shower before you rinse out conditioner. Read the simple routine.",
     L(SRC, "hairstyles", "U04"), "Swap list: brushing straight hair wet becomes letting it dry partway first; any brush becomes a wide-tooth comb; starting at the roots becomes starting at the ends."),
    ("U06", PINS[4]["slug"], DRY, "Dry scalp flakes? The wrong conditioner or scalp oil can cause them",
     "Dry scalp flakes? The AAD says flakes can come from not shampooing often enough or from the wrong conditioner, oil or scalp moisturizer for your hair type. Wash based on how oily your hair gets. Flakes not going away? See a dermatologist. Read more.",
     L(WSC, "dry-scalp", "U06"), "Card: the wrong conditioner, oil or scalp moisturizer for your hair type can cause flakes, and so can not shampooing often enough."),
    ("U08", PINS[5]["slug"], DRY, "Dry scalp care: some hair products strip your scalp’s oils. 3 checks",
     "Dry scalp care starts with your shelf. The AAD says some hair products dry and irritate the scalp by stripping its oils. Choose fragrance-free and read the ingredient list (FDA), and keep leave-in conditioner on your hair only. Read the dry scalp guide.",
     L(DSS, "dry-scalp", "U08"), "Checklist for a dry scalp: some hair products strip the scalp’s oils, choose fragrance-free, read the ingredient list; leave-in conditioner goes on hair only."),
    ("U09", PINS[6]["slug"], SPA, "Head spa at home: scalp serum on wet or dry hair? Check the label",
     "Head spa at home with a scalp serum? Wet, damp or dry depends on the product, so your label comes first. Aftergrow goes on a clean, dry scalp: a few drops along the part, massage for 1 to 2 minutes, leave it in. Read how to use a scalp serum.",
     L(HTU, "scalp-care", "U09"), "Split card: your product’s label says wet, damp or dry; Aftergrow goes on a clean, dry scalp, a few drops at a time."),
    ("U05", PINS[7]["slug"], PRD, "Fragrance-free scalp serum: what’s on Aftergrow’s ingredient list",
     "Fragrance-free scalp serum, explained: Aftergrow is water-based, with five peptides that condition the scalp and six plant extracts, including rosemary and eucalyptus. No added fragrance, parabens, sulfates or silicones. Contains soy and wheat. See every ingredient.",
     L(ING_P, "product", "U05"), "Grid of four boxes: five peptides, six plant extracts, water-based, no added fragrance; free from parabens, sulfates and silicones; contains soy and wheat."),
    ("U10", PINS[8]["slug"], HC, "Biotin for hair and blood tests: what to tell whoever orders the test",
     "Biotin for hair? The FDA says taking more than the recommended daily intake can cause falsely high or low blood test results. Check your label for biotin (vitamin B7) and tell whoever orders your test (MedlinePlus). Read more before you start.",
     L(SUP, "supplements", "U10"), "Checklist: check your label for biotin (vitamin B7); above the daily intake it can cause false blood test results; tell whoever orders the test."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
