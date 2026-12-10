"""Batch 16 (2026-12-10): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-10, no new articles since Nov 26). make-hair-look-thicker and thin-hairline-styling are at their cap and the
other haircut and hairstyle pages are mined out, so neither board ships this run. Dry scalp: one fresh angle from
oily-scalp-dry-hair (relying only on dry shampoo could lead to an itchy, scaly rash, AAD). Then lightly used pages,
each with an angle no live pin has taken: curly or coarse hair drier with age (why-is-my-hair-so-dry), shampoo just
your roots (oily-scalp-dry-hair), what silicones do (why-is-my-hair-so-dry, 2025 review), breakage near the part from
color touch-ups (breakage-or-shedding), switching to fragrance-free one swap at a time and a rash on the side of the
face from shampoo (fragrance-free-hair-routine), and the 24-hour skin test (how-to-use-a-scalp-serum).
Every fact is on the linked page or the fact sheet.
Usage: python3 -I batch16.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, THIN, O50, DRY, HC, PRD

OILY = J + "oily-scalp-dry-hair"
DRYH = J + "why-is-my-hair-so-dry"
BREAK = J + "breakage-or-shedding"
FFREE = J + "fragrance-free-hair-routine"
HOWTO = J + "how-to-use-a-scalp-serum"

PINS = [
    dict(id="X01", slug="dry-shampoo-itchy-scalp-rash", field="espresso", arch="contrast", h_size=104,
         headline="Dry shampoo<br>and an itchy scalp",
         defs=[("What it does", "Absorbs oil. It<br>doesn’t clean hair."),
               ("When to wash", "After one or two<br>dry shampoos."),
               ("Only dry shampoo?", "It could lead to an<br>itchy, scaly rash.")],
         tip="Source: American Academy of Dermatology."),
    dict(id="X02", slug="hair-over-50-drier-curly-coarse", field="butter", arch="checklist", h_size=104,
         headline="Curly or coarse<br>hair getting drier?",
         items=["Condition the whole<br>length after every wash.", "Comb thick curls in the<br>shower, in conditioner.",
                "It may need washing<br>less often now."],
         note="Sources: Cleveland Clinic and AAD."),
    dict(id="X03", slug="shampoo-just-your-roots", field="porcelain", arch="swap", h_size=116,
         headline="Oily roots,<br>dry ends?", band_h=470, list_top=250,
         rows=[("Shampoo on every inch", "Shampoo just the roots"),
               ("Rubbing it into the lengths", "Let the rinse carry it"),
               ("Conditioner on the scalp", "Conditioner on the ends")]),
    dict(id="X04", slug="what-silicones-do-on-hair", field="white", arch="list2", h_size=104,
         headline="What silicones<br>do on hair", item_size=50, gap=56,
         items=["A thin film around<br>each strand.", "Less friction when<br>you comb and style.",
                "Shine, and a barrier<br>against humidity."],
         note="Some build up: clarify now and then."),
    dict(id="X05", slug="breakage-near-part-color-touch-ups", field="espresso", arch="checklist", h_size=104,
         headline="Short pieces<br>near your part?",
         items=["No white bulb and shorter?<br>That points to breakage.", "Space touch-ups: 8 to 10<br>weeks or longer in winter.",
                "Have only one service:<br>color, perm or relaxer."],
         note="Sources: AAD and Cleveland Clinic."),
    dict(id="X06", slug="switch-to-fragrance-free-one-swap-at-a-time", field="white", arch="checklist", h_size=104,
         headline="Going<br>fragrance-free?",
         items=["List what you use now<br>and check each label.", "Use up what doesn’t<br>bother you, then swap.",
                "Write down the date<br>you start each one."],
         note="One product at a time, so you know what changed."),
    dict(id="X07", slug="scalp-serum-skin-test-behind-the-ear", field="porcelain", arch="checklist", h_size=104,
         headline="Starting a<br>scalp serum?",
         items=["Label gives its own<br>skin test? Follow it.", "Ours: a few drops behind<br>your ear, wait 24 hours.",
                "Stop use if<br>irritation occurs."],
         note="Sensitive skin? Test it first."),
    dict(id="X08", slug="rash-on-side-of-face-shampoo", field="butter", arch="contrast", h_size=104,
         headline="A rash on the side<br>of your face?",
         defs=[("The clue", "Where a rash shows up<br>is often the biggest clue."),
               ("A suspect", "Shampoo or conditioner<br>running down your face."),
               ("The tip", "Rinse so they don’t<br>run down your face.")],
         tip="Source: American Academy of Dermatology."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("X01", PINS[0]["slug"], DRY, "Itchy scalp and dry shampoo: why you still need water washes",
     "Itchy scalp on dry shampoo days? The AAD says dry shampoo absorbs oil but doesn’t clean hair, so wash with shampoo and water after one or two uses. Using only dry shampoo could lead to seborrheic dermatitis, an itchy, scaly rash. Read more.",
     L(OILY, "dry-scalp", "X01"), "Card on dry shampoo and an itchy scalp: it absorbs oil but doesn’t clean hair, wash after one or two uses, only dry shampoo could lead to an itchy, scaly rash."),
    ("X02", PINS[1]["slug"], O50, "Hair over 50 and curly or coarse getting drier? 3 changes",
     "Hair over 50 feeling drier? Cleveland Clinic says oil production typically drops with age, especially after menopause, and curly or coarse hair tends to be drier. The AAD says condition the whole length after every wash and comb thick, curly hair in the shower. Read more.",
     L(DRYH, "over-50", "X02"), "Checklist for curly or coarse hair that feels drier than it used to: condition the whole length after every wash, comb thick curls in the shower in conditioner, it may need washing less often now."),
    ("X03", PINS[2]["slug"], SPA, "Head spa at home: dry ends? Shampoo just your roots",
     "Head spa at home with oily roots and dry ends? Cleveland Clinic says shampooing just your roots cleans your scalp and removes excess oil, and keeps your ends from getting too dry and breaking. The AAD says let the rinse flow through the lengths. Read the routine.",
     L(OILY, "scalp-care", "X03"), "Swap list for oily roots and dry ends: shampoo just the roots, let the rinse carry it through the lengths, conditioner on the ends instead of the scalp."),
    ("X04", PINS[3]["slug"], HC, "Silicones in hair products: what the thin film on each strand does",
     "Silicones in hair products form a thin film around each strand, says a 2025 dermatology review. It cuts friction when you comb and style, helps hair hold moisture, adds shine and helps control frizz. Some, such as dimethicone, can build up, so clarify now and then. Read more.",
     L(DRYH, "ingredients", "X04"), "List of what silicones do on hair: a thin film around each strand, less friction when you comb and style, shine and a barrier against humidity; some build up, so clarify now and then."),
    ("X05", PINS[4]["slug"], THIN, "Thinning hair near your part, or breakage from color touch-ups?",
     "Thinning hair near your part may be breakage: short pieces with no white bulb at the root usually broke off. Damaged hair is fragile, says the AAD, so space color touch-ups (every 8 to 10 weeks or longer in winter) and have only one service. Read more.",
     L(BREAK, "thinning", "X05"), "Checklist for short pieces near the part: no white bulb and shorter points to breakage, space color touch-ups to 8 to 10 weeks or longer in winter, have only one service."),
    ("X06", PINS[5]["slug"], HC, "Fragrance-free hair care: how to switch your routine one swap at a time",
     "Fragrance-free hair care, one swap at a time. List each product and whether Fragrance, Parfum or Perfume is on its label. Use up what doesn’t bother you, change one product at a time and note the date you start each. Stop anything that gives a rash or burn (FDA).",
     L(FFREE, "ingredients", "X06"), "Checklist for switching to fragrance-free: list what you use now and check each label, use up what doesn’t bother you then swap, write down the date you start each one."),
    ("X07", PINS[6]["slug"], PRD, "Scalp serum skin test: behind the ear, 24 hours, before you start",
     "Starting a scalp serum with sensitive skin? Test it first. If a label gives its own skin test, follow it. For Aftergrow, put a few drops behind your ear and wait 24 hours, and stop use if irritation occurs. Read how to use a scalp serum.",
     L(HOWTO, "product", "X07"), "Checklist before starting a scalp serum: follow the label’s own skin test, for Aftergrow a few drops behind the ear and wait 24 hours, stop use if irritation occurs."),
    ("X08", PINS[7]["slug"], HC, "Shampoo rash? Why a rash on the side of your face is a clue",
     "The AAD says where a rash appears is often the biggest clue, and a rash on the side of your face can be a reaction to shampoo or conditioner. Keep them from running down your face when you rinse. An itchy rash that won’t go or keeps coming back? See a dermatologist.",
     L(FFREE, "ingredients", "X08"), "Card on a rash on the side of the face: where a rash shows up is often the biggest clue, shampoo or conditioner running down the face is a suspect, rinse so they don’t run down your face."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
