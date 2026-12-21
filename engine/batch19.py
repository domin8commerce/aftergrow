"""Batch 19 (2026-12-21): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-21) and no new Journal article has gone up since Dec 13, so the haircut and hairstyle boards still have no
page with an unused angle. First Learn pass (Monday, 21+ pins live 21+ days): R04 (714 impressions, 7 saves) and
Q04 (176 impressions, 3 saves, live 30 days) are winners on Head spa at home, so each gets its first fresh variant
(new headline angle, layout, field and hook; same page, facts and board). The rest come from unused angles on pages
verified Dec 14 and Dec 17 (re-read through Shopify today): dry scalp in season first, then thinning and ingredients.
Every fact is on the linked page.
Usage: python3 -I batch19.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, THIN, DRY, HC, PRD

MATTERS = J + "why-scalp-care-matters"
CLEAN = J + "how-to-clean-your-scalp"
HYAL = J + "hyaluronic-acid-hair-serum"
TINGLE = J + "scalp-serum-tingle"
COVID = J + "hair-shedding-after-covid"
CYCLE = J + "hair-growth-cycle"
NIAC = J + "niacinamide-for-scalp"
HABIT = J + "daily-scalp-routine-habit"

PINS = [
    dict(id="R04b", slug="what-your-scalp-shows-in-your-hair", field="butter", arch="list2", h_size=92,
         headline="What your scalp<br>shows in your hair.", item_size=50, gap=56,
         items=["Flakes on dark clothes?<br>Wash regularly.", "Greasy soon after washing?<br>Wash as often as it gets oily.",
                "Dull, coated roots?<br>Shampoo on the scalp.", "Flakes that won’t go?<br>See a dermatologist."],
         note="Source: American Academy of Dermatology."),
    dict(id="Q04b", slug="scalp-buildup-4-swaps", field="porcelain", arch="swap", h_size=120,
         headline="Scalp<br>buildup?<br>4 swaps.", band_h=520, list_top=140,
         rows=[("Shampoo on the lengths", "Shampoo on the scalp"),
               ("Leave-in on the scalp", "Leave-in on hair only"),
               ("Dry shampoo for days", "Wash after one or two uses"),
               ("Lots of product, no clarifying", "Clarify once or twice a month")]),
    dict(id="AA01", slug="hyaluronic-acid-label-names", field="white", arch="label", h_size=108,
         headline="Hyaluronic acid<br>on a label.",
         notes=[("Hyaluronic Acid", "The plain name."),
                ("Sodium Hyaluronate", "Its sodium salt."),
                ("Potassium Hyaluronate", "Its potassium salt."),
                ("Most to least.", "Its place doesn’t give<br>the exact amount.")]),
    dict(id="AA02", slug="dry-scalp-hyaluronic-acid-or-glycerin", field="espresso", arch="contrast", h_size=100,
         headline="Dry scalp serum:<br>which&nbsp;humectant?",
         defs=[("Hyaluronic acid", "Can bind water up to<br>1,000 times its volume."),
               ("Glycerin", "The most effective humectant,<br>a 2016 review says."),
               ("Both", "Draw in water. The research<br>is on skin, not hair.")],
         tip="Aftergrow uses glycerin, second on its label."),
    dict(id="AA03", slug="tea-tree-peppermint-label-names", field="butter", arch="label", h_size=108,
         headline="Tea tree or<br>peppermint inside?",
         notes=[("Melaleuca Alternifolia", "Tea tree leaf oil."),
                ("Mentha Piperita", "Peppermint oil."),
                ("Reacted to fragrance?", "Take more care."),
                ("Burning or stinging?", "Stop using it.")]),
    dict(id="AA04", slug="shedding-after-covid-about-20-percent", field="porcelain", arch="bignum", h_size=104,
         headline="Shedding after<br>covid: about 1 in 5.", big="20%", big_label="about this many in studies,<br>the AAD says.",
         lines=["Mild covid can still be followed by it.", "Pneumonia, scarlet fever and flu can too.",
                "It eases on its own for most people."]),
    dict(id="AA05", slug="why-shedding-starts-months-after-illness", field="espresso", arch="steps", h_size=96,
         headline="Why shedding<br>starts months later.",
         steps=[("A high fever or<br>a severe illness.", "Can switch many growing<br>hairs to resting at once."),
                ("They rest a few months.", "The hairs stay in place."),
                ("New hairs push them out.", "So the shed shows up<br>after you feel better.")],
         foot="Source: DermNet."),
    dict(id="AA06", slug="hair-growth-cycle-numbers-vary", field="espresso", arch="contrast", h_size=104,
         headline="Hair growth cycle:<br>the numbers vary.",
         defs=[("DermNet", "Growing phase 2 to 6 years,<br>85% to 90% of follicles."),
               ("Cleveland Clinic", "Growing phase up to 4 years,<br>80% to 90% of follicles."),
               ("So", "Take all of these<br>as rough figures.")],
         tip="Figures for human scalp hair."),
    dict(id="AA07", slug="niacinamide-scalp-serum-label-checklist", field="porcelain", arch="checklist", h_size=104,
         headline="Niacinamide in<br>a scalp serum?",
         items=["Find it on the<br>ingredient list.", "Look for a %: most skin<br>care has 5% or less.", "Stop if your<br>scalp reacts."],
         note="Sensitive skin? Start low, says Cleveland<br>Clinic. The studies were on faces."),
    dict(id="AA08", slug="missed-a-day-of-scalp-serum", field="white", arch="checklist", h_size=104,
         headline="Missed a day of<br>scalp serum?",
         items=["Pick it up at<br>your next cue.", "No extra drops to<br>make up for it.", "Missing often? Try<br>a different cue."],
         note="In habit research, one missed day<br>didn’t seriously set it back."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("R04b", PINS[0]["slug"], SPA, "Scalp care routine: what flaky, greasy or coated roots are telling you",
     "Scalp care routine basics from the AAD: flakes on dark clothes, roots that look greasy soon after washing, or dull, coated roots each have a simple first step, from washing regularly to putting shampoo on your scalp. Flakes that won’t go? See a dermatologist. Read more.",
     L(MATTERS, "scalp-care", "R04b"), "List of what your scalp shows in your hair: flakes on dark clothes, roots greasy soon after washing, dull coated roots, flakes that won’t go away (see a dermatologist), with first steps from the AAD."),
    ("Q04b", PINS[1]["slug"], SPA, "How to clean your scalp: 4 swaps for scalp buildup",
     "How to clean your scalp without a long routine: put shampoo on your scalp, not the lengths, keep leave-in on your hair, wash after one or two dry shampoos, and clarify once or twice a month if you use lots of styling product. Read the full guide.",
     L(CLEAN, "scalp-care", "Q04b"), "Four swaps for scalp buildup: shampoo on the scalp instead of the lengths, leave-in on hair only, wash after one or two dry shampoo uses, clarify once or twice a month with lots of styling product."),
    ("AA01", PINS[2]["slug"], HC, "Hyaluronic acid in hair products: 3 names to look for on the label",
     "Hyaluronic acid in a hair or scalp serum can be listed as Hyaluronic Acid, Sodium Hyaluronate or Potassium Hyaluronate. Ingredients run from most to least, so where it sits on the list doesn’t give the exact amount. Read the label guide.",
     L(HYAL, "ingredients", "AA01"), "Label card: hyaluronic acid can be listed as Hyaluronic Acid, Sodium Hyaluronate or Potassium Hyaluronate; ingredients run from most to least, so its place doesn’t give the exact amount."),
    ("AA02", PINS[3]["slug"], DRY, "Dry scalp serum: hyaluronic acid or glycerin, two humectants compared",
     "Dry scalp serum ingredients compared: a 2021 review says hyaluronic acid can bind water up to 1,000 times its volume, and a 2016 review calls glycerin the most effective humectant. All of this research is on skin, not hair. Read the comparison.",
     L(HYAL, "dry-scalp", "AA02"), "Side-by-side card: hyaluronic acid can bind water up to 1,000 times its volume; glycerin is the most effective humectant per a 2016 review, second on Aftergrow’s label; all research on skin, not hair."),
    ("AA03", PINS[4]["slug"], DRY, "Tea tree or peppermint in a scalp serum: 2 names to find on the label",
     "Thinking about a scalp serum with tea tree or peppermint? Read the list for Melaleuca Alternifolia (tea tree) leaf oil or Mentha Piperita (peppermint) oil. Reacted to fragrance before? Take more care. Burning or stinging means stop. Read the checklist.",
     L(TINGLE, "dry-scalp", "AA03"), "Label card: Melaleuca Alternifolia is tea tree leaf oil, Mentha Piperita is peppermint oil; if you have reacted to fragrance take more care; if it burns or stings, stop using it."),
    ("AA04", PINS[5]["slug"], THIN, "Hair shedding after covid: about 20% of people in studies, the AAD says",
     "Hair shedding after covid is common: the AAD says about 20% of people in studies shed, and you don’t need severe covid. Pneumonia, scarlet fever and the flu can do the same, especially with a high fever. It eases on its own for most people. Read more.",
     L(COVID, "thinning", "AA04"), "Big number card: about 20% of people in studies shed hair after covid, mild covid can still be followed by it, pneumonia, scarlet fever and flu can too, and it eases on its own for most."),
    ("AA05", PINS[6]["slug"], THIN, "Hair shedding months after being sick? Why it starts so late",
     "Hair shedding months after being sick? A high fever or a severe illness can push many growing hairs into their resting phase at once. They stay in place a few months, then new hairs push them out, DermNet explains. Read the timeline.",
     L(COVID, "thinning", "AA05"), "Three steps: a high fever or severe illness can switch many growing hairs to resting at once, they rest a few months, then new hairs push them out, so the shed shows up after you feel better."),
    ("AA06", PINS[7]["slug"], THIN, "Hair growth cycle: how long the growing phase lasts depends on the source",
     "Hair growth cycle figures vary by source: DermNet gives 2 to 6 years of growth with 85% to 90% of follicles growing, while Cleveland Clinic says up to four years and 80% to 90%. Take them all as rough figures. Read more.",
     L(CYCLE, "thinning", "AA06"), "Side-by-side card: DermNet gives a growing phase of 2 to 6 years with 85% to 90% of follicles growing; Cleveland Clinic gives up to 4 years with 80% to 90%; take them as rough figures."),
    ("AA07", PINS[8]["slug"], HC, "Niacinamide scalp serum: a 3-step label checklist",
     "Niacinamide in a scalp serum? Find it on the ingredient list and look for a percentage: Cleveland Clinic says most skin care has 5% or less, and to start low with sensitive skin. The studies were on faces, not scalps. Stop if your scalp reacts. Read more.",
     L(NIAC, "ingredients", "AA07"), "Checklist for niacinamide in a scalp serum: find it on the ingredient list, most skin care has 5% or less, stop if your scalp reacts; start low with sensitive skin."),
    ("AA08", PINS[9]["slug"], PRD, "Scalp serum routine: what to do if you miss a day",
     "Missed a day of your scalp serum routine? Pick it up at your next cue and use the amount your label gives, with no extra drops. In habit research, one missed day didn’t seriously set the habit back. Missing often? Try another cue. Read more.",
     L(HABIT, "product", "AA08"), "Checklist for a missed day of scalp serum: pick it up at your next cue, no extra drops to make up for it, if you miss often try a different cue."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
