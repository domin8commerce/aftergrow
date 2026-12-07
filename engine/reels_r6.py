"""Reels R6: seven Reels written on the Dec 7, 2026 run (AG44 to AG50).

Metricool stops publishing after about 20 posts a month (Oct: 21 went out, Nov: 20, then "You have reached your
Metricool account limit"). Dec 1 to 7 used 14, so only about 6 posts are left in December. This run schedules the
first three Reels on both networks (Dec 8 to 10) and keeps AG47 to AG50 ready for January, when the allowance resets.
Instagram, Dec 1 to 5 (all under 300 reached, so noise): 99 to 109 reached (AG42 only 5), 3-second view rate 7.6 to
29.6%, average watch 1.7 to 3.7 s. The best opener was again a number (AG39 "30 to 150 hairs", 29.6%, 1 share); the
worst a question (AG38 flakes, 7.6%). So this week leans on numbers and "don't" lines, mostly from pages no Reel has
used yet: color-treated-hair-care, how-to-clean-your-scalp, why-is-my-hair-greasy, why-has-my-hair-texture-changed
and types-of-scalp-treatments, plus itchy scalp in season and the BAD "1 in 3" hook.
Facts come only from the RUNBOOK fact sheet and the Journal page map. "Hair loss" never appears on screen.
"""
from reels_r1 import caps, AAD

CC = "Cleveland Clinic"
BAD = "British Association of Dermatologists"
FDA = "FDA"
REVIEW15 = "2015 hair cosmetics review"
REVIEW18 = "2018 review of hair aging"

_AG44 = caps(
    "Hair dye this week? Don't scratch or brush your scalp for three days before.\n\n"
    "That's FDA advice. The FDA also says not to dye an irritated, sunburned or damaged scalp, and on dye day to wear "
    "gloves, time it and rinse your scalp well.\n\n"
    "The FDA says you can react to a dye even if you've used it before. Follow all the label directions, including the skin "
    "test they describe.",
    "Save this for dye day, and send it to a friend who colors her hair.",
    "Scalp rules for dye day, and how to care for colored hair, are in the first comment.")

_AG45 = caps(
    "Shedding with no clear cause?\n\n"
    "The British Association of Dermatologists says that for 1 in 3 people diagnosed with telogen effluvium, no cause "
    "is found. Shed hairs fall out at the end of their resting phase. Excessive shedding often stops on its own as "
    "the body readjusts, says the American Academy of Dermatology.\n\n"
    "Shedding and hair loss aren't the same thing. A dermatologist can tell which you have, and some people have both.",
    "Save this, and send it to a friend who's shedding and can't say why.",
    "Shedding or something more, and how to tell, is in the first comment.")

_AG46 = caps(
    "Smelly scalp? The most common cause is buildup.\n\n"
    "Cleveland Clinic says the most common cause is a buildup of skin cells, sweat and sebum, and that dry shampoo's "
    "cleansing power is only minimal. If you use a lot of styling products, it suggests a clarifying shampoo once or "
    "twice a month.\n\n"
    "The American Academy of Dermatology says to shampoo your scalp, not the whole length, to wash after one or two "
    "dry shampoos, and to keep leave-in conditioner off your scalp. If a smelly scalp won't go away, see a provider.",
    "Save this for wash day, and send it to a friend who lives on dry shampoo.",
    "How to clean your scalp, and what builds up, is in the first comment.")

_AG47 = caps(
    "Itchy scalp that won't quit?\n\n"
    "See a dermatologist if an itchy scalp isn't improving, if it comes with hair loss, a rash or pain, or if "
    "over-the-counter products don't help. Cleveland Clinic says skin that becomes painful or swollen, or drains "
    "fluid, can be a sign of infection.\n\n"
    "The American Academy of Dermatology says even dandruff and a dry scalp can be tricky to tell apart without a "
    "dermatologist.",
    "Save this for winter, and send it to a friend who can't stop scratching.",
    "When an itchy scalp needs a dermatologist is in the first comment.")

_AG48 = caps(
    "Roots greasy a day after you wash?\n\n"
    "A 2015 hair cosmetics review says fine, straight hair can carry scalp oil very well. Cleveland Clinic says gels, "
    "hairspray, creams and hair serums can build up, and conditioner on the scalp can make it greasy.\n\n"
    "If an oily scalp bothers you, Cleveland Clinic says washing daily may be fine, and finer hair may need washing at "
    "least every other day. It also says oil glands tend to get less active with age.",
    "Save this for wash day, and send it to a friend whose roots are greasy by noon.",
    "Why hair gets greasy so fast, and how often to wash, is in the first comment.")

_AG49 = caps(
    "Hair texture changing? MedlinePlus says texture can change with age.\n\n"
    "In the largest study a 2018 review of hair aging describes, women's strand width peaked near 40, then fell. One "
    "study found hair got curvier with age, and frizz is neighboring hairs curving differently.\n\n"
    "Hormones, heat styling, chemical services and a recent shed are other common causes. See a dermatologist for "
    "patches, scaling, itching or pain.",
    "Save this, and send it to a friend whose hair isn't behaving like it used to.",
    "Why hair texture changes, and the common causes, are in the first comment.")

_AG50 = caps(
    "Scalp scrub? About 30 seconds.\n\n"
    "A scrub removes dead skin cells and rinses off. The American Academy of Dermatology says to exfoliate with small "
    "circular motions for about 30 seconds, then rinse with lukewarm water.\n\n"
    "Cleveland Clinic advises against oil directly on the scalp. If you oil your hair, the method in our Journal is a "
    "pea-sized amount on dry hair, middle to ends, for 20 minutes to an hour, then wash it out.",
    "Save this for your next scalp day, and send it to a friend who loves a head spa.",
    "Serum, scrub, mask or oil, and how to use a scalp scrub gently, are in the first comment.")

REELS = [
 dict(id="AG44", audio="1549201939908190", pillar="routine", kicker="Dye day", field="espresso", page="/blogs/journal/color-treated-hair-care",
      scenes=[
        dict(t="hook", lines=["Hair dye", "this week?", "Don&#39;t <mark>brush</mark>", "your scalp."], sub="Not for three days before, says the&nbsp;FDA."),
        dict(t="big", label="Don&#39;t scratch or brush your scalp for", num="3", caption="days before you&nbsp;dye.", capsize=76, source=FDA),
        dict(t="checks", title="Skip dye day if your scalp&nbsp;is", items=["Irritated.", "Sunburned.", "Damaged."], source=FDA),
        dict(t="checks", title="On dye&nbsp;day", items=["Wear&nbsp;gloves.", "Time&nbsp;it.", "Rinse your scalp&nbsp;well."], source=FDA),
        dict(t="say", label="Used it before?", title="You can still <mark>react</mark> to a&nbsp;dye.", source=FDA),
        dict(t="cta", title="Save this for dye&nbsp;day.", line="Send it to a friend who colors her&nbsp;hair.")],
      hashtags=["haircolor", "hairdye", "homehaircolor", "coloredhair", "haircaretips"],
      ig=_AG44[0], fb=_AG44[1], fb_comment="Hair color care, and scalp rules for dye day: {link}"),

 dict(id="AG45", audio="587460186676938", pillar="shedding", kicker="Shedding", field="butter", page="/blogs/journal/hair-shedding-vs-hair-loss",
      scenes=[
        dict(t="hook", lines=["Shedding with", "no clear", "<mark>cause</mark>?"], sub="A figure from UK&nbsp;dermatologists."),
        dict(t="big", label="Diagnosed with telogen effluvium? No cause is found for", num="1&nbsp;in&nbsp;3", caption="people.", capsize=76, source=BAD),
        dict(t="say", title="Shed hairs fall out at the end of their <mark>resting</mark>&nbsp;phase."),
        dict(t="say", title="Excessive shedding often stops on its&nbsp;<mark>own</mark>.", body="As the body&nbsp;readjusts.", source=AAD),
        dict(t="say", label="Shedding or something more?", title="A <mark>dermatologist</mark> can tell. Some people have&nbsp;both."),
        dict(t="cta", title="Save&nbsp;this.", line="Send it to a friend who&#39;s shedding and can&#39;t say&nbsp;why.")],
      hashtags=["hairshedding", "telogeneffluvium", "hairfall", "hairfacts", "haircaretips"],
      ig=_AG45[0], fb=_AG45[1], fb_comment="Shedding or something more? How to tell: {link}"),

 dict(id="AG46", audio="1033455569449469", pillar="scalp-care", kicker="Scalp buildup", field="espresso", page="/blogs/journal/how-to-clean-your-scalp",
      scenes=[
        dict(t="hook", lines=["Smelly scalp?", "The most common", "cause: <mark>buildup</mark>."], sub="What builds up, and what&nbsp;helps."),
        dict(t="say", label="The most common cause", title="A buildup of skin cells, sweat and&nbsp;<mark>sebum</mark>.", source=CC),
        dict(t="say", title="Dry shampoo&#39;s cleansing power is only&nbsp;<mark>minimal</mark>.", source=CC),
        dict(t="checks", title="What&nbsp;helps", items=["Shampoo the scalp, not the&nbsp;lengths.", "Wash after one or two dry&nbsp;shampoos.",
             "Keep leave&#8209;in off the&nbsp;scalp."], source=AAD),
        dict(t="say", label="Lots of styling products?", title="Clarifying shampoo once or twice a&nbsp;<mark>month</mark>.", source=CC),
        dict(t="cta", title="Save this for wash&nbsp;day.", line="Send it to a friend who lives on dry&nbsp;shampoo.")],
      hashtags=["scalpcare", "scalpbuildup", "clarifyingshampoo", "dryshampoo", "washday"],
      ig=_AG46[0], fb=_AG46[1], fb_comment="How to clean your scalp, and what builds up: {link}"),

 dict(id="AG47", audio="1386811643506297", pillar="scalp-care", kicker="Itchy scalp", field="butter", page="/blogs/journal/can-dry-scalp-cause-hair-loss",
      scenes=[
        dict(t="hook", lines=["Itchy scalp", "that won&#39;t", "<mark>quit</mark>?"], sub="Signs it&#39;s time to see a&nbsp;dermatologist."),
        dict(t="checks", title="See a dermatologist&nbsp;if", items=["It isn&#39;t&nbsp;improving.", "It comes with a rash or&nbsp;pain.",
             "Over&#8209;the&#8209;counter products don&#39;t&nbsp;help."]),
        dict(t="say", label="Painful, swollen or draining?", title="That can be a sign of&nbsp;<mark>infection</mark>.", source=CC),
        dict(t="say", title="Even dandruff and dry scalp can be <mark>tricky</mark> to tell&nbsp;apart.", body="A dermatologist can&nbsp;tell.", source=AAD),
        dict(t="cta", title="Save this for&nbsp;winter.", line="Send it to a friend who can&#39;t stop&nbsp;scratching.")],
      hashtags=["itchyscalp", "dryscalp", "scalpcare", "winterhaircare", "dermatologist"],
      ig=_AG47[0], fb=_AG47[1], fb_comment="When an itchy scalp needs a dermatologist: {link}"),

 dict(id="AG48", audio="2271125906413476", pillar="scalp-care", kicker="Greasy roots", field="espresso", page="/blogs/journal/why-is-my-hair-greasy",
      scenes=[
        dict(t="hook", lines=["Roots greasy", "a day after", "you <mark>wash</mark>?"], sub="What can make roots look&nbsp;oily."),
        dict(t="say", title="Fine, straight hair can carry scalp oil very&nbsp;<mark>well</mark>.", source=REVIEW15),
        dict(t="checks", title="What can build&nbsp;up", items=["Gels and&nbsp;hairspray.", "Creams and hair&nbsp;serums."], source=CC),
        dict(t="say", label="Oily scalp bothering you?", title="Washing <mark>daily</mark> may be&nbsp;fine.", body="Finer hair: at least every other&nbsp;day.", source=CC),
        dict(t="say", title="Oil glands tend to get less active with&nbsp;<mark>age</mark>.", source=CC),
        dict(t="cta", title="Save this for wash&nbsp;day.", line="Send it to a friend whose roots are greasy by&nbsp;noon.")],
      hashtags=["greasyhair", "oilyscalp", "finehair", "washday", "haircaretips"],
      ig=_AG48[0], fb=_AG48[1], fb_comment="Why hair gets greasy so fast, and how often to wash: {link}"),

 dict(id="AG49", audio="1326560949104401", pillar="over-40", kicker="Hair texture", field="butter", page="/blogs/journal/why-has-my-hair-texture-changed",
      scenes=[
        dict(t="hook", lines=["Hair texture", "changing?", "It can be <mark>age</mark>."], sub="What one review of hair aging&nbsp;found."),
        dict(t="big", label="In one large study, women&#39;s strand width peaked near", num="40", caption="then&nbsp;fell.", capsize=76, source=REVIEW18),
        dict(t="say", title="One study found hair got <mark>curvier</mark> with&nbsp;age.", body="Frizz is neighboring hairs curving&nbsp;differently.", source=REVIEW18),
        dict(t="checks", title="Other common&nbsp;causes", items=["Hormones.", "Heat&nbsp;styling.", "Chemical&nbsp;services.", "A recent&nbsp;shed."]),
        dict(t="say", label="Patches, scaling, itching or pain?", title="See a&nbsp;<mark>dermatologist</mark>."),
        dict(t="cta", title="Save&nbsp;this.", line="Send it to a friend whose hair isn&#39;t behaving like it used&nbsp;to.")],
      hashtags=["hairtexture", "frizzyhair", "haircareover40", "haircareover50", "finehair"],
      ig=_AG49[0], fb=_AG49[1], fb_comment="Why hair texture changes, and the common causes: {link}"),

 dict(id="AG50", audio="1579921342191993", pillar="scalp-care", kicker="Scalp scrub", field="espresso", page="/blogs/journal/types-of-scalp-treatments",
      scenes=[
        dict(t="hook", lines=["Scalp scrub?", "About <mark>30</mark>", "seconds."], sub="How to use one&nbsp;gently."),
        dict(t="say", title="A scrub removes dead skin cells, then rinses&nbsp;<mark>off</mark>."),
        dict(t="big", label="Small circular motions for about", num="30", caption="seconds. Then rinse with lukewarm&nbsp;water.", capsize=64, source=AAD),
        dict(t="say", label="Scalp oil?", title="Cleveland Clinic advises against oil directly on the&nbsp;<mark>scalp</mark>.", source=CC),
        dict(t="checks", title="If you oil your&nbsp;hair", items=["Dry hair, a pea&#8209;sized&nbsp;amount.", "Middle to&nbsp;ends.",
             "20 minutes to an hour, then wash&nbsp;out."]),
        dict(t="cta", title="Save this for your next scalp&nbsp;day.", line="Send it to a friend who loves a head&nbsp;spa.")],
      hashtags=["scalpscrub", "scalpcare", "headspa", "headspaathome", "hairoiling"],
      ig=_AG50[0], fb=_AG50[1], fb_comment="Serum, scrub, mask or oil, and how to use a scalp scrub gently: {link}"),
]
