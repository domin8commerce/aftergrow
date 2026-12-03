"""Batch 14 (2026-12-03): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-03). make-hair-look-thicker and thin-hairline-styling are at their cap, so the haircut and hairstyle boards
draw on how-fast-does-hair-grow (three sources on growth speed) and sun-protection-hair-scalp (which hair the sun
hits harder). The dry scalp pages are mined out: every angle left would repeat J04, K04, S07 or U08, so none ship
this run. Then head spa season: greasier roots after a new leave-on product (why-is-my-hair-greasy, page angle 3,
unused) and leave-in conditioner on the scalp can cause buildup (how-to-clean-your-scalp, hook). Then thinning:
what to do while a stress shed passes (stress-and-hair-shedding, page angle 3; never calls a shed thinning hair),
and over-50: pool rules for colored hair (color-treated-hair-care; the description says the tips are for any age).
Every fact is on the linked page.
Usage: python3 -I batch14.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, STYLE, CUTS, THIN, O50

GROW = J + "how-fast-does-hair-grow"
SUN = J + "sun-protection-hair-scalp"
GREASY = J + "why-is-my-hair-greasy"
CLEAN = J + "how-to-clean-your-scalp"
STRESS = J + "stress-and-hair-shedding"
COLOR = J + "color-treated-hair-care"

PINS = [
    dict(id="V01", slug="how-fast-does-hair-grow-3-sources", field="butter", arch="bignum", h_size=100,
         headline="How fast does<br>hair grow back<br>after a cut?", big="½ inch", big_label="a month, about (MedlinePlus).",
         bars=[("MedlinePlus", 45, "About half an inch a month"), ("Cleveland Clinic", 90, "Half an inch to one inch")],
         lines=["The speed depends on the person.", "Sources: MedlinePlus, Cleveland Clinic."]),
    dict(id="V02", slug="which-hair-the-sun-hits-harder", field="porcelain", arch="list2", h_size=104,
         headline="Fine hair?<br>The sun hits<br>it harder.", item_size=50, gap=56,
         items=["Fine and tightly coiled<br>hair (Cleveland Clinic).", "Light, blond and gray<br>hair: less melanin (AAD).",
                "Dyed or bleached hair<br>(Cleveland Clinic)."],
         note="UV can leave hair dry, brittle and frizzy (AAD)."),
    dict(id="V03", slug="greasy-roots-after-new-leave-on-product", field="white", arch="grid4", h_size=104,
         headline="Greasier roots<br>after a new<br>leave-on product?", label_size=54, cell_h=300, grid_top=96,
         cells=[dict(label="The amount", sub="What the label<br>gives, no more."),
                dict(label="Where it goes", sub="A scalp serum<br>stays off the lengths."),
                dict(label="When", sub="Wet or dry scalp:<br>follow the label."),
                dict(label="The rest", sub="It adds to what’s<br>already on your hair.")],
         foot="Serums and styling products can build up (Cleveland Clinic)."),
    dict(id="V04", slug="leave-in-conditioner-on-scalp-buildup", field="espresso", arch="contrast", h_size=104,
         headline="Leave-in on<br>your scalp?",
         defs=[("On the scalp", "It can cause<br>build-up."),
               ("Where it goes", "On your<br>hair only."),
               ("How much", "The smallest amount<br>that does the job.")],
         tip="Source: American Academy of Dermatology."),
    dict(id="V05", slug="stress-shed-while-it-passes", field="butter", arch="checklist", h_size=104,
         headline="A shed after<br>stress? While<br>it passes:",
         items=["Skip harsh brushing<br>or combing.", "Limit heated tools.<br>Skip bleach and relaxers.",
                "Fiber powder or spray can<br>make hair look thicker."],
         note="Source: British Association of Dermatologists."),
    dict(id="V06", slug="colored-hair-pool-rules", field="white", arch="list2", h_size=104,
         headline="Colored hair<br>at the pool?", item_size=52, gap=56,
         items=["Wear a<br>swim cap.", "Rinse your hair<br>right after you swim.",
                "Then a swimmers’ shampoo<br>and a deep conditioner."],
         note="Source: American Academy of Dermatology."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("V01", PINS[0]["slug"], CUTS, "Haircuts for thin hair: how fast does hair grow back after a cut?",
     "Haircuts for thin hair, timed right: MedlinePlus says healthy hair grows about half an inch a month, DermNet says about 1 cm, and Cleveland Clinic gives half an inch to one inch. It says the speed depends on the person. Read how fast hair grows.",
     L(GROW, "haircuts", "V01"), "Big number card: hair grows about half an inch a month (MedlinePlus); Cleveland Clinic says half an inch to one inch, and the speed depends on the person."),
    ("V02", PINS[1]["slug"], STYLE, "Hairstyles for fine thin hair: which hair the sun hits harder",
     "Hairstyles for fine, thin hair need sun cover too. Cleveland Clinic says fine and tightly coiled hair are hit harder, and so is dyed or bleached hair. The AAD adds light, blond and gray hair. UV can leave hair dry, brittle and frizzy. Read more.",
     L(SUN, "hairstyles", "V02"), "List card: the sun hits fine and tightly coiled hair harder, plus light, blond and gray hair and dyed or bleached hair; UV can leave hair dry, brittle and frizzy."),
    ("V03", PINS[2]["slug"], SPA, "Greasy roots after a new leave-on product? 4 things to check",
     "Greasy roots after a new leave-on product? Cleveland Clinic says serums and styling products can build up. Check the amount, keep a scalp serum off the lengths, follow the label for a wet or dry scalp, and count what’s already on your hair. Read more.",
     L(GREASY, "scalp-care", "V03"), "Grid of four checks for greasier roots: the amount on the label, a scalp serum stays off the lengths, wet or dry as the label says, and the products already on your hair."),
    ("V04", PINS[3]["slug"], SPA, "Head spa at home: leave-in conditioner on your scalp can cause buildup",
     "Head spa at home starts with where products go. The AAD says leave-in conditioner on the scalp can cause build-up, so put it on your hair only and use the smallest amount that does the job. Shampoo goes on the scalp. Read how to clean your scalp.",
     L(CLEAN, "scalp-care", "V04"), "Card: leave-in conditioner on the scalp can cause build-up; it goes on your hair only, in the smallest amount that does the job."),
    ("V05", PINS[4]["slug"], THIN, "Hair shedding after stress? 3 gentle things to do while it passes",
     "Hair shedding after a hard time? The British Association of Dermatologists advises avoiding harsh brushing, limiting heated tools and skipping bleaching or relaxing. Fibre powders or sprays give the look of greater thickness. Lasts past six months? See your doctor.",
     L(STRESS, "thinning", "V05"), "Checklist for a shed after stress: skip harsh brushing or combing, limit heated tools and skip bleach and relaxers, fiber powder or spray can make hair look thicker."),
    ("V06", PINS[5]["slug"], O50, "Fine thin hair over 50 and colored? 3 AAD pool rules for any colored hair",
     "Fine thin hair over 50 and colored? These AAD tips are for any colored hair, at any age and with any hair type: wear a swim cap, rinse your hair right after swimming, then wash with a swimmers’ shampoo and follow with a deep conditioner. Read the color care guide.",
     L(COLOR, "over-50", "V06"), "List of three pool rules for colored hair: wear a swim cap, rinse your hair right after you swim, then a swimmers’ shampoo and a deep conditioner."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
