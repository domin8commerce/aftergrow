"""Batch 17 (2026-12-14): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-14). The haircut and hairstyle pages are capped or mined out and the dry scalp pages are mined out, so this
run verified four published Journal articles through the Shopify connector and draws on them:
hyaluronic-acid-hair-serum (humectants on a dry, tight scalp; binds up to 1,000 times its volume, research is on
skin), niacinamide-for-scalp (the oil studies were on faces), daily-scalp-routine-habit (66 days on average to feel
automatic; tie it to a cue; carry-on rule) and hair-growth-cycle (85% to 90% of follicles growing; the growth phase
gets shorter with age). Head spa and New Year routine searches peak in January.
Every fact is on the linked page or the fact sheet.
Usage: python3 -I batch17.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, THIN, O50, DRY, HC, PRD

HYAL = J + "hyaluronic-acid-hair-serum"
NIAC = J + "niacinamide-for-scalp"
HABIT = J + "daily-scalp-routine-habit"
CYCLE = J + "hair-growth-cycle"

PINS = [
    dict(id="Y01", slug="dry-scalp-humectants-need-a-seal", field="porcelain", arch="contrast", h_size=104, brand_on="espresso",
         headline="Dry, tight scalp?<br>Read the humectants.",
         defs=[("Humectants", "Draw in water: glycerin,<br>hyaluronic acid."),
               ("The catch", "They can increase water<br>loss from the skin."),
               ("So formulas", "Mostly pair them with<br>occlusives that seal.")],
         tip="Source: 2016 review, Indian Journal of Dermatology."),
    dict(id="Y02", slug="hyaluronic-acid-1000-times-its-volume", field="butter", arch="bignum", h_size=104,
         headline="Hyaluronic acid,<br>in one number.", big="1000", big_label="Up to this many times<br>its volume in water.",
         lines=["The research is on skin, not hair strands.", "Also on labels: sodium hyaluronate."]),
    dict(id="Y03", slug="niacinamide-oily-scalp-studies-were-on-faces", field="espresso", arch="contrast", h_size=104,
         headline="Niacinamide for<br>an oily scalp?",
         defs=[("The study", "2% niacinamide lowered<br>facial oil in two small trials."),
               ("The catch", "It didn’t include<br>the scalp."),
               ("On the label", "Most skin care has<br>5% or less.")],
         tip="Sources: Cleveland Clinic and a 2006 study."),
    dict(id="Y04", slug="66-days-for-a-scalp-routine-to-stick", field="porcelain", arch="bignum", h_size=104,
         headline="How long until a<br>routine sticks?", big="66", big_label="days, on average,<br>to feel automatic.",
         lines=["With wide variation between people.", "Missing one day didn’t seriously set it back."]),
    dict(id="Y05", slug="make-a-scalp-step-stick", field="white", arch="checklist", h_size=104,
         headline="Make a scalp<br>step stick.",
         items=["Tie it to a step you<br>already do every day.", "Same time, same place,<br>bottle where you’ll see it.",
                "Missed a day? Pick it<br>up at your next cue."],
         note="Simple actions turn automatic faster."),
    dict(id="Y06", slug="scalp-serum-carry-on-liquids-rule", field="butter", arch="checklist", h_size=104,
         headline="Scalp serum<br>on a trip?",
         items=["Carry-on liquids: 3.4 oz<br>(100 mL) or less each.", "Ours is 1 fl oz (30 mL),<br>under that limit.",
                "Keep your cue: after you<br>brush your teeth at night."],
         note="Source: Transportation Security Administration."),
    dict(id="Y07", slug="most-of-your-hair-is-growing-now", field="porcelain", arch="cycle", h_size=100,
         headline="Most of your hair<br>is growing now.", deck="85% to 90% of follicles.", deck_size=60,
         nodes=[("Growing", "2 to 6 years", "solid"), ("Transition", "2 to 3 weeks", "butter"),
                ("Resting", "about 3 months", "hollow")],
         note="Shedding is part of the normal cycle.<br>Figures from DermNet."),
    dict(id="Y08", slug="hair-over-50-shorter-growth-phase", field="espresso", arch="list2", h_size=104,
         headline="Hair over 50 and<br>the growth phase.", item_size=50, gap=56,
         items=["The growth phase gets<br>shorter with age.", "Stress can<br>shorten it too.",
                "A short hair may be<br>a broken one instead."],
         note="Growth-phase facts: DermNet."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("Y01", PINS[0]["slug"], DRY, "Dry scalp and humectants: why formulas pair them with a seal",
     "Dry scalp? Humectants like glycerin and hyaluronic acid draw in water. A 2016 dermatology review calls them a double-edged weapon: they can increase water loss from the skin, so formulas mostly pair them with occlusives that seal water in. Read more.",
     L(HYAL, "dry-scalp", "Y01"), "Card on humectants for a dry, tight scalp: they draw in water, they can increase water loss from the skin, so formulas mostly pair them with occlusives that seal."),
    ("Y02", PINS[1]["slug"], HC, "Hyaluronic acid in hair serum: it can bind up to 1,000 times its volume",
     "Hyaluronic acid in a hair or scalp serum is there to hold water: a 2021 review says it can bind up to 1,000 times its volume. The research is about skin, and none of it tests hair strands. On a label, look for sodium or potassium hyaluronate too. Read more.",
     L(HYAL, "ingredients", "Y02"), "Big number card: hyaluronic acid can bind up to 1,000 times its volume in water; the research is on skin, not hair strands; also listed as sodium hyaluronate."),
    ("Y03", PINS[2]["slug"], HC, "Niacinamide for oily scalp? What the oil studies actually tested",
     "Niacinamide for an oily scalp? A 2% niacinamide moisturizer lowered facial oil in two small trials, but the study didn’t include the scalp. Cleveland Clinic says most skin care has 5% or less, and to start low if your skin is sensitive. Read more.",
     L(NIAC, "ingredients", "Y03"), "Card on niacinamide and an oily scalp: 2% niacinamide lowered facial oil in two small trials, the study didn’t include the scalp, most skin care has 5% or less."),
    ("Y04", PINS[3]["slug"], SPA, "Head spa at home: 66 days, on average, for a daily step to stick",
     "Head spa at home routine for the new year? In the habit research a 2012 review describes, a daily action took 66 days on average to feel automatic, with wide variation. Missing one day didn’t seriously set it back. Tie it to a cue you already do. Read more.",
     L(HABIT, "scalp-care", "Y04"), "Big number card: 66 days, on average, for a daily routine to feel automatic, with wide variation between people; missing one day didn’t seriously set it back."),
    ("Y05", PINS[4]["slug"], SPA, "Scalp care routine that sticks: tie it to a step you already do",
     "A scalp care routine sticks when you tie it to something you already do every day, like brushing your teeth at night, at the same time and place. Keep the bottle where you’ll see it. Missed a day? Pick it up at your next cue. Simple actions become automatic faster. Read more.",
     L(HABIT, "scalp-care", "Y05"), "Checklist to make a scalp step stick: tie it to a step you already do every day, same time and place with the bottle in sight, missed a day then pick it up at your next cue; simple actions turn automatic faster."),
    ("Y06", PINS[5]["slug"], PRD, "Scalp serum in your carry-on: the 3.4 oz liquids rule and a 1 oz bottle",
     "Flying with a scalp serum? The Transportation Security Administration allows carry-on liquids of 3.4 ounces (100 mL) or less per item. Aftergrow’s 1 fl oz (30 mL) bottle is under that limit. Keep the same cue on the road and the cap tight. Read more.",
     L(HABIT, "product", "Y06"), "Travel checklist for a scalp serum: carry-on liquids 3.4 oz (100 mL) or less each, a 1 fl oz (30 mL) bottle is under the limit, keep your cue after brushing your teeth at night."),
    ("Y07", PINS[6]["slug"], THIN, "Thinning hair and the growth cycle: 85% to 90% of hairs are growing",
     "Thinning hair worries? Most of your scalp hair is growing at any time: DermNet puts 85% to 90% of follicles in the growth phase, which lasts 2 to 6 years, then 2 to 3 weeks of transition and about 3 months of rest. Shedding is part of the cycle. Read more.",
     L(CYCLE, "thinning", "Y07"), "Cycle diagram: growing for 2 to 6 years, transition for 2 to 3 weeks, resting for about 3 months; 85% to 90% of follicles are growing at any time."),
    ("Y08", PINS[7]["slug"], O50, "Fine thin hair over 50: the hair growth phase gets shorter with age",
     "Fine thin hair over 50? DermNet says the growth phase of the hair cycle gets shorter with age, and that stress can shorten it too. A short hair may also be a broken one. Ask a dermatologist if shedding doesn’t ease. Read more.",
     L(CYCLE, "over-50", "Y08"), "List card for hair over 50: the growth phase gets shorter with age, stress can shorten it too, a short hair may be a broken one instead."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
