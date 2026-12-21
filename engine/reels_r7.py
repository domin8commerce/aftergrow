"""Reels R7: seven Reels written on the Dec 21, 2026 run (AG51 to AG57), for January.

Metricool publishes about 20 posts a month on this account (Oct: 21, Nov: 20, Dec: 20, all used by Dec 10). Nothing
more can go out in December, so AG47 to AG50 take Jan 1 to 4 and these follow from Jan 5. meta.py now caps each month.
Instagram, Dec 6 to 10 (all under 300 reached, so noise): 106 to 120 reached, 3-second view rate 5.4 to 23.3%, average
watch 1.4 to 2.9 s, 1 share in total. The best openers were again a number or a "don't" line (AG45 "1 in 3", 23.3%;
AG44 "Don't brush", 18.5%); the weakest a plain question (AG40, 5.4%). So most hooks here lead with a number or a
plain verdict. All seven use Journal pages no Reel has used: daily-scalp-routine-habit (New Year), hair-growth-cycle,
hair-shedding-after-covid (flu season), scalp-serum-tingle and hyaluronic-acid-hair-serum (dry, itchy scalp season),
homemade-hair-serum (rice water trend) and niacinamide-for-scalp.
Facts come only from the RUNBOOK fact sheet and the Journal page map. "Hair loss" never appears on screen.
"""
from reels_r1 import caps, AAD

CC = "Cleveland Clinic"
DN = "DermNet"
HABIT = "2012 review, British Journal of General Practice"
HA21 = "2021 review, Molecules"
HUM16 = "2016 review, Indian Journal of Dermatology"
NIA06 = "2006 study, Journal of Cosmetic and Laser Therapy"

_AG51 = caps(
    "New routine? Give it about 66 days.\n\n"
    "A 2012 review in the British Journal of General Practice found a daily action took 66 days on average to feel "
    "automatic, with wide variation. Simple actions became automatic faster than more involved routines, and missing "
    "one day did not seriously set the habit back.\n\n"
    "Tie a scalp routine to a cue you already have: after brushing your teeth at night, after drying your hair, or "
    "when you put on pajamas. A tick sheet can help.",
    "Save this for the new year, and send it to a friend starting a new routine.",
    "How to make a daily scalp routine stick is in the first comment.")

_AG52 = caps(
    "At any time, most hair is growing.\n\n"
    "DermNet says 85% to 90% of follicles are in the growing phase, which lasts 2 to 6 years. Then comes a short "
    "transition of 2 to 3 weeks, and a resting phase of about 3 months. Hairs aren't all in the same phase at once.\n\n"
    "DermNet also says the growing phase gets shorter with age, and stress can shorten it. Shedding 50 to 100 hairs a "
    "day is normal, says the American Academy of Dermatology.",
    "Save this, and send it to a friend who worries about every hair in the brush.",
    "The hair growth cycle, phase by phase, is in the first comment.")

_AG53 = caps(
    "Shedding a few months after the flu or covid?\n\n"
    "The American Academy of Dermatology says shedding after covid usually begins 2 to 3 months after and lasts 3 to 6 "
    "months, then eases on its own for most people. In studies, about 20% of people had it. It can follow a mild case "
    "too.\n\n"
    "Pneumonia, scarlet fever and flu can trigger shedding too, especially with a high fever. See a board-certified "
    "dermatologist if you're unsure why, or if it seems dramatic or patchy.",
    "Save this, and send it to a friend who's been sick this winter.",
    "Shedding after covid or the flu, and when to see a dermatologist, is in the first comment.")

_AG54 = caps(
    "Should a scalp product tingle?\n\n"
    "No source in our Journal article links a tingle to how well a product works. Cleveland Clinic says contact "
    "dermatitis can burn or sting, and an irritant rash may appear in minutes. If a product burns or stings, stop "
    "using it.\n\n"
    "With signs of contact dermatitis, Cleveland Clinic says not to use essential oils like tea tree until you contact "
    "a provider, because new products can make the rash worse. See a provider if a rash blisters, hurts, comes back "
    "or doesn't go within a week.",
    "Save this, and send it to a friend who thinks a tingle means it's working.",
    "Should a scalp serum tingle? The answer is in the first comment.")

_AG55 = caps(
    "Hyaluronic acid for a dry scalp? Here's what the research tested.\n\n"
    "A 2021 review in Molecules says hyaluronic acid can bind water up to 1,000 times its volume. Cleveland Clinic says "
    "reactions are rare. The research is on skin, and none of the sources in our Journal article tests hair strands.\n\n"
    "A 2016 review in the Indian Journal of Dermatology says humectants draw in water but can also increase water loss, "
    "so they're mostly combined with occlusives that seal water in. On a label it may appear as Hyaluronic Acid, Sodium "
    "Hyaluronate or Potassium Hyaluronate.",
    "Save this for label reading, and send it to a friend whose scalp feels tight in winter.",
    "Hyaluronic acid for hair and scalp, and what the research tested, is in the first comment.")

_AG56 = caps(
    "Rice water for your hair? Not proven.\n\n"
    "Cleveland Clinic says the starch acts like a conditioner on the cuticle and may help keep strands from fraying or "
    "breaking, but that isn't scientifically proven, and reported benefits are anecdotal.\n\n"
    "If you try it, Cleveland Clinic says to use it after washing for about 20 minutes, then rinse; not rinsing well "
    "could irritate. A long soak to ferment could add bacteria. With an inflamed scalp, it advises against it.",
    "Save this before you try it, and send it to a friend who saw rice water on her feed.",
    "Rice water, vinegar rinses and aloe, checked against the sources, are in the first comment.")

_AG57 = caps(
    "Niacinamide for an oily scalp? The oil studies were on faces.\n\n"
    "Niacinamide is a form of vitamin B3, also called nicotinamide. A 2006 study in the Journal of Cosmetic and Laser "
    "Therapy found a 2% niacinamide moisturizer lowered facial oil in two small trials, and the authors say it may be "
    "effective. Neither trial tested a scalp.\n\n"
    "Cleveland Clinic says most skin care has 5% or less, to start low if your skin is sensitive, and that niacinamide "
    "is generally gentle. Stop any product your scalp reacts to.",
    "Save this for label reading, and send it to a friend with an oily scalp.",
    "Niacinamide for the scalp, and what the studies tested, is in the first comment.")

REELS = [
 dict(id="AG51", pillar="routine", kicker="New routine", field="espresso", page="/blogs/journal/daily-scalp-routine-habit",
      scenes=[
        dict(t="hook", lines=["New routine?", "About <mark>66</mark> days", "to feel", "automatic."], sub="What one habit review&nbsp;found."),
        dict(t="big", label="On average, a daily action took", num="66", caption="days to feel automatic. With wide&nbsp;variation.", capsize=64, source=HABIT),
        dict(t="say", title="Simple actions became automatic&nbsp;<mark>faster</mark>.", body="Than more involved&nbsp;routines.", source=HABIT),
        dict(t="checks", title="Tie it to a&nbsp;cue", items=["After brushing your teeth at&nbsp;night.", "After drying your&nbsp;hair.",
             "When you put on&nbsp;pajamas."]),
        dict(t="say", label="Missed a day?", title="It didn&#39;t <mark>seriously</mark> set the habit&nbsp;back.", source=HABIT),
        dict(t="cta", title="Save this for the new&nbsp;year.", line="Send it to a friend starting a new&nbsp;routine.")],
      hashtags=["newyearroutine", "haircareroutine", "scalpcare", "habitbuilding", "selfcareroutine"],
      ig=_AG51[0], fb=_AG51[1], fb_comment="How to make a daily scalp routine stick: {link}"),

 dict(id="AG52", pillar="shedding", kicker="Growth cycle", field="butter", page="/blogs/journal/hair-growth-cycle",
      scenes=[
        dict(t="hook", lines=["At any time,", "most hair", "is <mark>growing</mark>."], sub="The hair growth cycle, phase by&nbsp;phase."),
        dict(t="big", label="Follicles in the growing phase:", num="85&nbsp;to&nbsp;90%", caption="Growing for 2 to 6&nbsp;years.", capsize=76, source=DN),
        dict(t="list", title="Then", items=["A transition: 2 to 3&nbsp;weeks.", "Rest: about 3&nbsp;months."], source=DN),
        dict(t="say", title="The growing phase gets <mark>shorter</mark> with&nbsp;age.", body="Stress can shorten it&nbsp;too.", source=DN),
        dict(t="say", label="Shedding 50 to 100 a day?", title="That&#39;s&nbsp;<mark>normal</mark>.", source=AAD),
        dict(t="cta", title="Save&nbsp;this.", line="Send it to a friend who worries about every hair in the&nbsp;brush.")],
      hashtags=["hairgrowthcycle", "hairshedding", "hairfacts", "hairscience", "haircaretips"],
      ig=_AG52[0], fb=_AG52[1], fb_comment="The hair growth cycle, phase by phase: {link}"),

 dict(id="AG53", pillar="shedding", kicker="After an illness", field="espresso", page="/blogs/journal/hair-shedding-after-covid",
      scenes=[
        dict(t="hook", lines=["Shedding after", "the flu or", "<mark>covid</mark>?"], sub="When it usually starts after covid, and&nbsp;eases."),
        dict(t="big", label="Shedding after covid usually begins", num="2&nbsp;to&nbsp;3", caption="months&nbsp;after.", capsize=76, source=AAD),
        dict(t="say", label="How long?", title="It usually lasts 3 to 6 months, then&nbsp;<mark>eases</mark>.", body="On its own, for&nbsp;most.", source=AAD),
        dict(t="say", title="Pneumonia, scarlet fever and flu can trigger it&nbsp;<mark>too</mark>.", body="Especially with a high&nbsp;fever.", source=AAD),
        dict(t="checks", title="See a dermatologist&nbsp;if", items=["You&#39;re unsure&nbsp;why.", "It seems&nbsp;dramatic.", "It&#39;s&nbsp;patchy."], source=AAD),
        dict(t="cta", title="Save&nbsp;this.", line="Send it to a friend who&#39;s been sick this&nbsp;winter.")],
      hashtags=["hairshedding", "telogeneffluvium", "hairfall", "hairfacts", "haircaretips"],
      ig=_AG53[0], fb=_AG53[1], fb_comment="Shedding after covid or the flu, and when to see a dermatologist: {link}"),

 dict(id="AG54", pillar="scalp-care", kicker="Scalp tingle", field="butter", page="/blogs/journal/scalp-serum-tingle",
      scenes=[
        dict(t="hook", lines=["Should a scalp", "product", "<mark>tingle</mark>?"], sub="What the sources&nbsp;say."),
        dict(t="say", title="No source here links a tingle to how well it&nbsp;<mark>works</mark>.", body="Burns or stings? Stop using&nbsp;it."),
        dict(t="say", title="Contact dermatitis can <mark>burn</mark> or&nbsp;sting.", body="An irritant rash may appear in&nbsp;minutes.", source=CC),
        dict(t="say", label="Signs of contact dermatitis?", title="Skip essential oils like tea&nbsp;<mark>tree</mark>.", body="Until you contact a&nbsp;provider.", source=CC),
        dict(t="checks", title="See a provider if a&nbsp;rash", items=["Blisters or&nbsp;hurts.", "Comes&nbsp;back.", "Doesn&#39;t go within a&nbsp;week."], source=CC),
        dict(t="cta", title="Save&nbsp;this.", line="Send it to a friend who thinks a tingle means it&#39;s&nbsp;working.")],
      hashtags=["itchyscalp", "sensitivescalp", "scalpcare", "teatreeoil", "contactdermatitis"],
      ig=_AG54[0], fb=_AG54[1], fb_comment="Should a scalp serum tingle? {link}"),

 dict(id="AG55", pillar="scalp-care", kicker="Hyaluronic acid", field="espresso", page="/blogs/journal/hyaluronic-acid-hair-serum",
      scenes=[
        dict(t="hook", lines=["Hyaluronic acid", "for a dry", "<mark>scalp</mark>?"], sub="What the research&nbsp;tested."),
        dict(t="big", label="It can bind water up to", num="1,000", caption="times its&nbsp;volume.", capsize=76, source=HA21),
        dict(t="say", label="The catch", title="The research is on&nbsp;<mark>skin</mark>.", body="None of the sources tests hair&nbsp;strands."),
        dict(t="say", title="Humectants draw in water, but can <mark>increase</mark> water loss&nbsp;too.", body="So they&#39;re mostly paired with&nbsp;occlusives.", source=HUM16),
        dict(t="checks", title="On a label, it may be&nbsp;called", items=["Hyaluronic&nbsp;Acid.", "Sodium&nbsp;Hyaluronate.", "Potassium&nbsp;Hyaluronate."]),
        dict(t="cta", title="Save this for label&nbsp;reading.", line="Send it to a friend whose scalp feels tight in&nbsp;winter.")],
      hashtags=["hyaluronicacid", "dryscalp", "scalpcare", "winterhaircare", "haircareingredients"],
      ig=_AG55[0], fb=_AG55[1], fb_comment="Hyaluronic acid for hair and scalp, and what the research tested: {link}"),

 dict(id="AG56", pillar="ingredients", kicker="Rice water", field="butter", page="/blogs/journal/homemade-hair-serum",
      scenes=[
        dict(t="hook", lines=["Rice water", "for your hair?", "Not <mark>proven</mark>."], sub="What Cleveland Clinic&nbsp;says."),
        dict(t="say", title="The starch may act like a <mark>conditioner</mark> on the&nbsp;cuticle.", source=CC),
        dict(t="say", label="The evidence", title="Reported benefits are&nbsp;<mark>anecdotal</mark>.", source=CC),
        dict(t="checks", title="If you try&nbsp;it", items=["After washing, about 20&nbsp;minutes.", "Then rinse it out&nbsp;well.",
             "Don&#39;t ferment it: a long soak could add&nbsp;bacteria."], source=CC),
        dict(t="say", label="Inflamed scalp?", title="Cleveland Clinic advises&nbsp;<mark>against</mark>&nbsp;it.", source=CC),
        dict(t="cta", title="Save this before you try&nbsp;it.", line="Send it to a friend who saw rice water on her&nbsp;feed.")],
      hashtags=["ricewater", "ricewaterforhair", "haircaremyths", "homemadehaircare", "haircaretips"],
      ig=_AG56[0], fb=_AG56[1], fb_comment="Rice water, vinegar rinses and aloe, checked against the sources: {link}"),

 dict(id="AG57", pillar="ingredients", kicker="Niacinamide", field="espresso", page="/blogs/journal/niacinamide-for-scalp",
      scenes=[
        dict(t="hook", lines=["Niacinamide", "for an oily", "<mark>scalp</mark>?"], sub="What the oil studies&nbsp;tested."),
        dict(t="say", title="Niacinamide is a form of vitamin&nbsp;<mark>B3</mark>.", body="Also called&nbsp;nicotinamide.", source=DN),
        dict(t="big", label="In two small trials, a moisturizer with", num="2%", caption="niacinamide lowered facial&nbsp;oil.", capsize=76, source=NIA06),
        dict(t="say", label="The catch", title="Those trials were on <mark>faces</mark>, not&nbsp;scalps."),
        dict(t="checks", title="Reading a&nbsp;label", items=["Most skin care has 5% or&nbsp;less.", "Sensitive skin? Start&nbsp;low."], source=CC),
        dict(t="cta", title="Save this for label&nbsp;reading.", line="Send it to a friend with an oily&nbsp;scalp.")],
      hashtags=["niacinamide", "oilyscalp", "scalpcare", "haircareingredients", "skincareingredients"],
      ig=_AG57[0], fb=_AG57[1], fb_comment="Niacinamide for the scalp, and what the studies tested: {link}"),
]
