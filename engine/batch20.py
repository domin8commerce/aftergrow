"""Batch 20 (2026-12-24): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-24) and every page that serves the haircut, hairstyle and dry scalp boards is capped or mined out, so this
batch opens four Journal articles verified today through the Shopify connector (published, sourced, no weight-loss
content): vitamins-in-hair-serums, peptide-hair-treatment-or-scalp-serum, scalp-serum-thick-hair and
judge-hair-product-claims. Q04 (winner, Head spa at home) gets its second variant (Q04c: myth vs fact, contrast
layout, butter field; same page, facts and board). R04 gets none: its page is at 7 of 8 and every angle on it is
already live. Every fact is on the linked page.
Usage: python3 -I batch20.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, HC, PRD

CLEAN = J + "how-to-clean-your-scalp"
VIT = J + "vitamins-in-hair-serums"
PEP = J + "peptide-hair-treatment-or-scalp-serum"
THICK = J + "scalp-serum-thick-hair"
CLAIMS = J + "judge-hair-product-claims"

PINS = [
    dict(id="Q04c", slug="scalp-buildup-is-dry-shampoo-enough", field="butter", arch="contrast", h_size=100,
         headline="Scalp buildup<br>and dry shampoo.", brand_on="espresso",
         defs=[("The myth", "Dry shampoo can stand<br>in for a wash."),
               ("The fact", "It isn’t meant to replace<br>washing, the AAD says."),
               ("So", "Wash after one or<br>two dry shampoos.")],
         tip="Itchy or burning scalp?<br>Stop using it."),
    dict(id="AB01", slug="collagen-hair-serum-what-harvard-says", field="porcelain", arch="contrast", h_size=104, brand_on="espresso",
         headline="Collagen in a<br>hair serum?",
         defs=[("What it is", "The most abundant<br>protein in the body."),
               ("On skin", "Its fibers are too large to get<br>through the outer layers."),
               ("Collagen peptides", "Research hasn’t shown<br>shorter ones do better.")],
         tip="Harvard Nutrition Source, on skin.<br>It doesn’t cover hair products."),
    dict(id="AB02", slug="vitamins-in-hair-serum-label-names", field="espresso", arch="label", h_size=108,
         headline="Vitamins on a<br>hair serum label.",
         notes=[("Ascorbic Acid", "Vitamin C."),
                ("Tocopherol", "One form of vitamin E."),
                ("Retinol", "A form of vitamin A."),
                ("The sources", "Cover skin, not hair<br>strands or the scalp.")]),
    dict(id="AB03", slug="face-serum-on-scalp-3-checks", field="white", arch="checklist", h_size=104,
         headline="A face serum<br>on your scalp?",
         items=["Ask a dermatologist<br>first.", "Vitamin C over 20%<br>risks serious irritation.", "Retinol: start slow,<br>every other day."],
         note="Skip retinol on sunburned, broken or<br>irritated skin. Cleveland Clinic, on skin."),
    dict(id="AB04", slug="peptides-for-hair-treatment-or-scalp-serum", field="espresso", arch="split", h_size=90, marks=False,
         headline="Peptides for hair:<br>where do they go?", split_top=110,
         item_size=40,
         left=("For the lengths", ["A conditioner<br>or mask.", "Works on the hair.<br>Many rinse out."]),
         right=("Scalp serum", ["Made for the skin<br>of your scalp.", "Usually stays on<br>until you wash."]),
         foot="The name won’t tell you. The directions will."),
    dict(id="AB05", slug="find-the-peptides-on-a-label", field="butter", arch="label", h_size=108,
         headline="Find the peptides<br>on a label.",
         notes=[("Hydrolyzed", "Before a protein name."),
                ("…peptide…", "Names with<br>peptide in them."),
                ("Where it goes", "The directions tell you,<br>not the name."),
                ("Aftergrow", "Five peptides, listed on<br>the Ingredients page.")]),
    dict(id="AB06", slug="scalp-serum-through-thick-hair-3-steps", field="porcelain", arch="steps", h_size=92,
         headline="Scalp serum<br>through thick hair.",
         steps=[("Make a part.", "Use the end of a comb<br>so you see the skin."),
                ("Clip the rest away.", "Soft clips keep it<br>off the part."),
                ("Drops on the part.", "Then part again a little<br>to the side.")],
         foot="Use the amount on your label, even with thick hair."),
    dict(id="AB07", slug="scalp-serum-by-hair-type", field="white", arch="list2", h_size=104, band_h=430, list_top=150,
         headline="Thick, curly or<br>long hair?", item_size=48, gap=52,
         items=["Thick: drops can sit on top.<br>Make smaller sections.", "Coarse: parts can close fast.<br>Hold them open with a clip.",
                "Curly: curls spring back.<br>Detangle on wash day.", "Long: lengths fall over.<br>Clip them up loosely."],
         note="More hair doesn’t mean more serum.<br>Use the amount on your label."),
    dict(id="AB08", slug="reading-hair-product-reviews-4-checks", field="espresso", arch="list2", h_size=108,
         headline="Reading hair<br>product reviews?", item_size=52, gap=60,
         items=["Consider the source.", "Look at the reviewer’s<br>other reviews.", "Watch for a burst of<br>reviews in a short time.",
                "Don’t trust stars alone."],
         note="Fake reviews aren’t always positive,<br>says the Federal Trade Commission."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("Q04c", PINS[0]["slug"], SPA, "Scalp buildup and dry shampoo: is it enough? What the AAD says",
     "Scalp buildup and dry shampoo: the AAD says dry shampoo isn’t meant to replace washing, so wash after one or two uses, and Cleveland Clinic says its cleansing power is only minimal. If your scalp itches or burns, stop using it. Read the full guide.",
     L(CLEAN, "scalp-care", "Q04c"), "Myth and fact card: the myth that dry shampoo can stand in for a wash; the AAD says it isn’t meant to replace washing, so wash after one or two dry shampoos; stop if your scalp itches or burns."),
    ("AB01", PINS[1]["slug"], HC, "Collagen hair serum? What Harvard says about collagen on skin",
     "Collagen hair serum, or a serum with collagen? Harvard’s Nutrition Source says collagen fibers are too large to get through the skin’s outer layers, and research hasn’t shown that shorter collagen peptides do better. It doesn’t cover hair products. Read more.",
     L(VIT, "ingredients", "AB01"), "Three-part card on collagen: the most abundant protein in the body, its fibers are too large to get through the skin’s outer layers, and research hasn’t shown collagen peptides do better."),
    ("AB02", PINS[2]["slug"], HC, "Vitamins in hair serums: the vitamin C, E and A names on a label",
     "Vitamins in hair serums go by other names on the ingredient list: Ascorbic Acid is vitamin C, Tocopherol is one form of vitamin E and Retinol is a form of vitamin A. The sources describe what they do on skin, not on hair or the scalp. Read the guide.",
     L(VIT, "ingredients", "AB02"), "Label card: Ascorbic Acid is vitamin C, Tocopherol is one form of vitamin E, Retinol is a form of vitamin A; the sources cover skin, not hair strands or the scalp."),
    ("AB03", PINS[3]["slug"], HC, "Vitamin C or retinol face serum on your scalp? 3 checks first",
     "Vitamin C or retinol face serum on your scalp? The sources don’t cover the scalp, so ask a dermatologist first. Cleveland Clinic says vitamin C over 20% risks serious irritation, and to start retinol slowly and skip sunburned, broken or irritated skin. Read more.",
     L(VIT, "ingredients", "AB03"), "Checklist for using a face serum on your scalp: ask a dermatologist first, vitamin C over 20% risks serious irritation, start retinol slowly every other day and skip sunburned, broken or irritated skin (Cleveland Clinic, on skin)."),
    ("AB04", PINS[4]["slug"], HC, "Peptides for hair: a conditioner for the lengths or a scalp serum?",
     "Peptides for hair: a peptide conditioner, mask or leave-in is usually made for the lengths, and many rinse out. A peptide scalp serum is made for the skin of your scalp and usually stays on. The directions tell you which. Read more.",
     L(PEP, "ingredients", "AB04"), "Split card: a peptide conditioner, mask or leave-in is for the lengths and many rinse out; a peptide scalp serum is made for the scalp and usually stays on; the directions tell you which."),
    ("AB05", PINS[5]["slug"], PRD, "Peptide scalp serum label: how to find the peptides on the list",
     "Peptide scalp serum or peptide conditioner, find the peptides on the label: look for hydrolyzed before a protein name, or names with peptide in them. The directions, not the name, tell you where it goes. Aftergrow lists five peptides. Read more.",
     L(PEP, "product", "AB05"), "Label card: look for hydrolyzed before a protein name or names with peptide in them; the directions tell you where it goes; Aftergrow lists five peptides on its Ingredients page."),
    ("AB06", PINS[6]["slug"], SPA, "Head spa at home with thick hair: get scalp serum to your scalp",
     "Head spa at home with thick, coarse or long hair? Make a part with the end of a comb, clip the rest away, put the drops on the skin along the part, then part again a little to the side. Use the amount your label gives. Read the guide.",
     L(THICK, "scalp-care", "AB06"), "Three steps for scalp serum through thick hair: make a part with the end of a comb, clip the rest away, put the drops on the part and part again a little to the side."),
    ("AB07", PINS[7]["slug"], PRD, "Scalp serum for thick hair: what gets in the way, by hair type",
     "Scalp serum for thick hair: drops can sit on top of dense hair, coarse hair can close the part quickly, curls spring back and long lengths fall over the part. Smaller sections, clips and loose twists help. Use the amount on your label. Read more.",
     L(THICK, "product", "AB07"), "List by hair type: thick hair, make smaller sections; coarse, hold the part open with a clip; curly, detangle on wash day; long, clip the lengths up loosely; use the amount on your label."),
    ("AB08", PINS[8]["slug"], PRD, "Scalp serum reviews: 4 checks from the Federal Trade Commission",
     "Reading scalp serum reviews? The Federal Trade Commission suggests you consider the source, look at the reviewer’s other reviews, watch for a burst of reviews in a short time and not trust stars alone. Fake reviews aren’t always positive. Read more.",
     L(CLAIMS, "product", "AB08"), "List of four checks for hair product reviews: consider the source, look at the reviewer’s other reviews, watch for a burst of reviews in a short time, don’t trust stars alone."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
