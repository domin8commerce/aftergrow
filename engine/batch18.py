"""Batch 18 (2026-12-17): the three haircut/hairstyle/over-50 articles are still unpublished (Shopify checked
2026-12-17), the haircut and hairstyle pages are capped or mined out, and the dry scalp pages are mined out. This run
verified three published Journal articles through the Shopify connector (sourced, no weight-loss content) and draws
on them: scalp-serum-tingle (burning or stinging can be contact dermatitis; tea tree oil allergy), homemade-hair-serum
(rice water, apple cider vinegar, DIY safety) and hair-shedding-after-covid (timeline and signs it is something else).
hair-shedding-after-an-operation was read and left out: it links the weight-loss surgery article.
Itchy scalp peaks January to February. Every fact is on the linked page.
Usage: python3 -I batch18.py <out_dir> [ID ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pinengine as E
import batch2  # noqa: F401  (registers the 15 batch-2 layouts)
from queue_build import L, J, SPA, THIN, DRY, HC

TINGLE = J + "scalp-serum-tingle"
HOME = J + "homemade-hair-serum"
COVID = J + "hair-shedding-after-covid"

PINS = [
    dict(id="Z01", slug="itchy-scalp-after-a-new-product", field="white", arch="checklist", h_size=104,
         headline="Itchy scalp after<br>a new product?",
         items=["Burning or stinging can<br>be contact dermatitis.", "An irritant rash can<br>appear in minutes.",
                "Stop using it. Don’t add<br>new products to a rash."],
         note="Blisters, pain, or not gone in a week?<br>See a provider. Source: Cleveland Clinic."),
    dict(id="Z02", slug="should-a-scalp-serum-tingle", field="espresso", arch="contrast", h_size=104,
         headline="Should a scalp<br>serum tingle?",
         defs=[("The tingle", "No source here links it<br>to how well it works."),
               ("Burning", "Can be a sign of<br>contact dermatitis."),
               ("Tea tree oil", "Most published allergic<br>reactions of any essential oil.")],
         tip="Sources: Cleveland Clinic and a 2016 review."),
    dict(id="Z03", slug="tea-tree-oil-on-your-scalp-checks", field="porcelain", arch="checklist", h_size=104,
         headline="Tea tree oil on<br>your scalp?",
         items=["Reacted to fragrance<br>before? Take more care.", "Skip neat, undiluted<br>oil on the skin.",
                "Keep the bottle closed<br>and cool."],
         note="Old oil is a bigger allergy risk,<br>a 2016 review says."),
    dict(id="Z04", slug="rice-water-for-hair-the-evidence", field="butter", arch="contrast", h_size=104,
         headline="Rice water<br>for hair?",
         defs=[("The idea", "Starch acts like a<br>conditioner on the cuticle."),
               ("The catch", "Reported benefits are<br>anecdotal, not proven."),
               ("On hair", "About 20 minutes,<br>then rinse it out well.")],
         tip="Source: Cleveland Clinic."),
    dict(id="Z05", slug="diy-scalp-rinse-safety-checks", field="white", arch="checklist", h_size=104,
         headline="Homemade scalp<br>rinse? Check first.",
         items=["Make a small batch:<br>it has no preservative.", "Wash your hands, keep<br>it out of your eyes.",
                "Stop if your<br>scalp reacts."],
         note="Inflamed scalp? Cleveland Clinic<br>advises against rice water."),
    dict(id="Z06", slug="apple-cider-vinegar-small-study", field="porcelain", arch="bignum", h_size=104,
         headline="Vinegar on skin,<br>one small study.", big="16", big_label="of 22 people reported<br>mild side effects.",
         lines=["Half the group had eczema.", "Vinegar diluted to 0.5% acetic acid.", "One forearm, 10 minutes a day, 14 days."]),
    dict(id="Z07", slug="shedding-after-covid-or-flu-timeline", field="butter", arch="timeline", h_size=108,
         headline="Shedding after<br>covid or the flu?",
         rows=[dict(unit="Month", num="0", lead="The illness.",
                    copy="Especially one with<br>a high fever."),
               dict(unit="Months", num="2–3", on=True, lead="Shedding starts.",
                    copy="Usually, after covid."),
               dict(unit="Lasts", num="3–6", lead="Months, usually.", copy="Then it eases on its own<br>for most people.")],
         note="Patchy, or past 6 months?<br>See a dermatologist. Sources: AAD, Cleveland Clinic."),
    dict(id="Z08", slug="shedding-after-illness-signs-to-check", field="espresso", arch="checklist", h_size=104,
         headline="After an illness?<br>3 signs to check.",
         items=["Round or oval bald<br>patches, not all over.", "Shedding past<br>6 months.",
                "Itching, burning, pain<br>or flaking."],
         note="Any of these? See a board-certified<br>dermatologist. Sources: AAD, Cleveland Clinic."),
]

# id, slug, board, title, description, link, alt
COPY = [
    ("Z01", PINS[0]["slug"], DRY, "Itchy scalp after a new product? When burning or stinging means stop",
     "Itchy scalp after a new product? Cleveland Clinic says contact dermatitis can burn or sting, and a rash from an irritant can appear in minutes. Stop using it and hold off on new products: they can worsen a rash. See a provider if it blisters, hurts or lasts a week. Read more.",
     L(TINGLE, "dry-scalp", "Z01"), "Checklist for an itchy scalp after a new product: burning or stinging can be contact dermatitis, an irritant rash can appear in minutes, stop using it and don’t add new products, which can make a rash worse."),
    ("Z02", PINS[1]["slug"], HC, "Should a scalp serum tingle? What the sources say about tea tree oil",
     "Should a scalp serum tingle? It doesn’t need to: no source on the page links a tingle to how well a product works. Burning or stinging can be a sign of contact dermatitis, and tea tree oil has caused the most published allergic reactions of any essential oil. Read more.",
     L(TINGLE, "ingredients", "Z02"), "Card on scalp serum tingle: none of the page’s sources link a tingle to how well it works, burning can be a sign of contact dermatitis, tea tree oil has the most published allergic reactions of any essential oil."),
    ("Z03", PINS[2]["slug"], HC, "Tea tree oil on your scalp? 3 checks before you use it",
     "Tea tree oil on your scalp? If you’ve reacted to fragrance or an essential oil before, take more care. Skip neat, undiluted oil on the skin, and keep the bottle closed and cool: old oil is a bigger allergy risk, a 2016 review says. Read the label checklist.",
     L(TINGLE, "ingredients", "Z03"), "Checklist for tea tree oil on the scalp: reacted to fragrance before then take more care, skip neat undiluted oil, keep the bottle closed and cool; old oil is a bigger allergy risk."),
    ("Z04", PINS[3]["slug"], HC, "Rice water for hair: what the starch may do and what isn’t proven",
     "Rice water for hair? Cleveland Clinic says its starch acts like a conditioner on the cuticle, but reported benefits are anecdotal, not proven. If you try it, soak the rice 30 minutes to two hours, leave it on hair about 20 minutes, then rinse well. Read more.",
     L(HOME, "ingredients", "Z04"), "Card on rice water for hair: starch acts like a conditioner on the cuticle, reported benefits are anecdotal, leave it on hair about 20 minutes then rinse it out."),
    ("Z05", PINS[4]["slug"], SPA, "Head spa at home with a homemade rinse? 3 safety checks first",
     "Head spa at home with a homemade rinse? A kitchen mix has no preservative, so make a small batch. Wash your hands first, keep it out of your eyes, and stop if your scalp reacts. With an inflamed scalp, Cleveland Clinic advises against rice water. Read more.",
     L(HOME, "scalp-care", "Z05"), "Checklist for a homemade scalp rinse: make a small batch because it has no preservative, wash your hands and keep it out of your eyes, stop if your scalp reacts."),
    ("Z06", PINS[5]["slug"], HC, "Apple cider vinegar for hair? A small skin study found mild side effects",
     "Apple cider vinegar for hair or scalp? In a small study, 16 of 22 people, half with eczema, reported mild side effects after soaking one forearm in vinegar diluted to 0.5% acetic acid, 10 minutes a day for 14 days. Dilute it and keep it off irritated skin. Read more.",
     L(HOME, "ingredients", "Z06"), "Big number card: 16 of 22 people reported mild side effects from apple cider vinegar diluted to 0.5% acetic acid on one forearm, 10 minutes a day for 14 days."),
    ("Z07", PINS[6]["slug"], THIN, "Hair shedding after covid or flu: when it starts and how long it lasts",
     "Hair shedding after covid or the flu? The AAD says it usually starts 2 to 3 months after covid and lasts 3 to 6 months, then eases on its own for most people. Illnesses with a high fever can do the same. Patchy, or past 6 months? See a dermatologist. Read more.",
     L(COVID, "thinning", "Z07"), "Timeline: the illness at month 0, shedding usually starts 2 to 3 months after covid, it lasts 3 to 6 months, then eases on its own for most people."),
    ("Z08", PINS[7]["slug"], THIN, "Hair shedding after an illness? 3 signs to see a dermatologist",
     "Hair shedding after an illness? The AAD suggests a board-certified dermatologist for patchy hair loss. Check too if shedding lasts past 6 months, or your scalp itches, burns, hurts or flakes: Cleveland Clinic says ordinary shedding shouldn’t. Read more.",
     L(COVID, "thinning", "Z08"), "Checklist of signs to check after an illness: round or oval bald patches, shedding past 6 months, itching, burning, pain or flaking; see a board-certified dermatologist."),
]

if __name__ == "__main__":
    E.PINS = PINS
    E.render(sys.argv[1], set(sys.argv[2:]) or None)
