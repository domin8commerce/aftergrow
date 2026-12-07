"""Batch 15 (2026-12-07): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-07). make-hair-look-thicker and thin-hairline-styling are at their cap, so the haircut and hairstyle boards
draw on the pages with room left: how-fast-does-hair-grow (habits keep length, they don't speed growth),
sun-protection-hair-scalp (any face sunscreen works on the part) and how-to-tame-flyaways (wash a leave-in out
within a week). The dry scalp pages are still mined out and the over-50 pages have no unused angle, so neither
ships this run. Then the rest, by fresh angle: breakage habit swaps (breakage-or-shedding, hook "wet hair breaks"),
scrub, oil or serum (types-of-scalp-treatments, page angle 1, head spa season), how a shed eases
(how-many-hairs-a-day, page angle 4), see a GP before a hair clinic (is-my-hair-thinning, National Health Service) and no need to wash
daily for exercise (why-is-my-hair-greasy, Cleveland Clinic). Every fact is on the linked page or the fact sheet.
Usage: python3 -I batch15.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, STYLE, CUTS, THIN

GROW = J + "how-fast-does-hair-grow"
SUN = J + "sun-protection-hair-scalp"
FLY = J + "how-to-tame-flyaways"
BREAK = J + "breakage-or-shedding"
TYPES = J + "types-of-scalp-treatments"
COUNT = J + "how-many-hairs-a-day"
THINQ = J + "is-my-hair-thinning"
GREASY = J + "why-is-my-hair-greasy"

PINS = [
    dict(id="W01", slug="growing-out-a-haircut-keep-length", field="butter", arch="checklist", h_size=104,
         headline="Growing out<br>a haircut?",
         items=["Conditioner after<br>every wash.", "Comb gently with a<br>wide-tooth comb.", "Go easy<br>on heat."],
         note="They help keep length. They don’t speed growth."),
    dict(id="W02", slug="any-face-sunscreen-works-on-your-part", field="espresso", arch="contrast", h_size=104,
         headline="Sunscreen for<br>your part?",
         defs=[("Which one", "Any face sunscreen<br>works on the scalp."),
               ("Dry or wet hair", "Apply it to dry<br>hair, at the part."),
               ("How strong", "30 or higher,<br>broad-spectrum.")],
         tip="Sources: AAD and a Skin Cancer<br>Foundation dermatologist."),
    dict(id="W03", slug="leave-in-wash-out-within-a-week", field="white", arch="checklist", h_size=104,
         headline="Leave-in on<br>fine hair?",
         items=["Wash it out<br>within a week.", "Keep it off<br>your scalp.", "Choose a lighter one<br>for fine, straight hair."],
         note="Source: American Academy of Dermatology."),
    dict(id="W04", slug="breakage-habit-swaps", field="porcelain", arch="swap", h_size=116,
         headline="Hair breaking,<br>not shedding?", band_h=470, list_top=250,
         rows=[("Rubbing hair dry", "Wrap it in a towel"),
               ("Combing straight hair wet", "Let it dry a bit first"),
               ("Hot tools most days", "Once a week or less")]),
    dict(id="W05", slug="scrub-oil-or-serum-where-each-goes", field="butter", arch="contrast", h_size=104,
         headline="Scrub, oil<br>or serum?",
         defs=[("Scrub", "Small circles, about<br>30 seconds, rinse."),
               ("Oil", "Not on the scalp.<br>Middle to ends."),
               ("Serum", "Follow its label.<br>Ours: clean, dry scalp.")],
         tip="Sources: AAD, Cleveland Clinic."),
    dict(id="W06", slug="how-a-shed-usually-eases", field="white", arch="list2", h_size=104,
         headline="How a shed<br>usually eases", item_size=50, gap=56,
         items=["Heavy at first, then a<br>peak after several months.", "Tapers over 6 to 9<br>months in most cases.",
                "Fullness may take many<br>months to come back."],
         note="Still heavy after 6 months? See your doctor."),
    dict(id="W07", slug="see-a-gp-before-a-hair-clinic", field="porcelain", arch="checklist", h_size=104,
         headline="Thinking about<br>a hair clinic?",
         items=["See a GP first, says<br>the UK’s health service.", "A dermatologist can<br>tell you the cause.",
                "Compare an earlier<br>photo of the same view."],
         note="Source: National Health Service."),
    dict(id="W08", slug="wash-after-every-workout", field="espresso", arch="contrast", h_size=104,
         headline="Wash after<br>every workout?",
         defs=[("Exercise", "No need to wash<br>daily for it."),
               ("Oily scalp", "Daily is fine if<br>it bothers you."),
               ("Finer hair", "At least every<br>other day.")],
         tip="Source: Cleveland Clinic."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("W01", PINS[0]["slug"], CUTS, "Haircuts for thin hair: growing one out? 3 habits that help keep length",
     "Haircuts for thin hair take time to grow out: about half an inch a month, says MedlinePlus. Habits from the AAD help keep the length: conditioner after washing, combing gently with a wide-tooth comb and limiting heat. They won’t speed growth. Read more.",
     L(GROW, "haircuts", "W01"), "Checklist for growing out a haircut: conditioner after every wash, comb gently with a wide-tooth comb, go easy on heat; these keep length and don’t speed growth."),
    ("W02", PINS[1]["slug"], STYLE, "Hairstyles for thin hair: any face sunscreen works on your part",
     "Hairstyles for thin hair leave the part in the sun. A Skin Cancer Foundation dermatologist says any face sunscreen works on the scalp and thinks sunscreen on dry hair works better than sprays on wet hair before styling. The AAD says 30 or higher, broad-spectrum.",
     L(SUN, "hairstyles", "W02"), "Card on sunscreen for your part: any face sunscreen works on the scalp, apply it to dry hair at the part, and 30 or higher, broad-spectrum."),
    ("W03", PINS[2]["slug"], STYLE, "Hairstyles for thin hair: how long can a leave-in conditioner stay in?",
     "Hairstyles for thin hair often lean on a leave-in. The AAD says wash a leave-in out within a week, keep it off your scalp, where build-up could irritate it, and choose a lighter one for fine, straight hair. Read how to tame flyaways.",
     L(FLY, "hairstyles", "W03"), "Checklist for a leave-in on fine hair: wash it out within a week, keep it off your scalp, choose a lighter one for fine, straight hair."),
    ("W04", PINS[3]["slug"], THIN, "Thinning hair breaking, not shedding? 3 AAD habit swaps",
     "Thinning hair that breaks instead of shedding? Damaged hair is fragile, so it tends to break, says the AAD. Wrap wet hair in a towel instead of rubbing, let straight hair dry a bit before you comb it, and use hot tools once a week or less. Read more.",
     L(BREAK, "thinning", "W04"), "Swap list: rubbing hair dry becomes wrapping it in a towel; combing straight hair wet becomes letting it dry a bit first; hot tools most days becomes once a week or less."),
    ("W05", PINS[4]["slug"], SPA, "Head spa at home: scalp scrub, hair oil or serum, where each one goes",
     "Head spa at home, sorted. A scrub: small circles for about 30 seconds, then rinse with lukewarm water (AAD). Cleveland Clinic advises against oil directly on the scalp; use it middle to ends, on dry hair. A serum follows its label: Aftergrow goes on a clean, dry scalp.",
     L(TYPES, "scalp-care", "W05"), "Card comparing three scalp products: a scrub in small circles for about 30 seconds then rinsed, oil kept off the scalp from middle to ends, and a serum used as its label says; Aftergrow goes on a clean, dry scalp."),
    ("W06", PINS[5]["slug"], THIN, "Hair shedding: how a shed usually eases over 6 to 9 months",
     "Hair shedding tends to follow a pattern. DermNet says a shed is heavy at first, peaks after several months and tapers over 6 to 9 months in most cases, though recovery may be incomplete in some. Still heavy after six months? The BAD says see your doctor. Read more.",
     L(COUNT, "thinning", "W06"), "List of how a shed usually eases: heavy at first with a peak after several months, tapering over 6 to 9 months in most cases, fullness taking many months to return."),
    ("W07", PINS[6]["slug"], THIN, "Is my hair thinning? See a GP before a hair clinic, says the UK’s health service",
     "Is my hair thinning, and should I book a hair clinic? The UK’s National Health Service says see a GP, your family doctor, before a commercial hair clinic. A dermatologist can tell you the cause, and an earlier photo of the same view beats memory. Read the four checks.",
     L(THINQ, "thinning", "W07"), "Checklist before a hair clinic: see a GP first, as the UK’s National Health Service says; a dermatologist can tell you the cause; compare with an earlier photo of the same view."),
    ("W08", PINS[7]["slug"], SPA, "Greasy hair after the gym? No need to wash daily for exercise",
     "Greasy hair after workouts? Cleveland Clinic says there’s no need to wash daily for exercise. An oily scalp can be washed daily if it bothers you, finer hair at least every other day, and curly hair not daily. Read why hair gets greasy.",
     L(GREASY, "scalp-care", "W08"), "Card on washing after workouts: no need to wash daily for exercise, daily is fine for an oily scalp if it bothers you, finer hair at least every other day."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
