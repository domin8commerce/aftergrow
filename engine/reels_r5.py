"""Reels R5: seven Reels for Dec 1 to 7, 2026.

Written on the Nov 30 run. Nothing has published since Nov 10: every post from Nov 11 on failed with "You have
reached your Metricool account limit", the same wall as Oct 20 to 31. In both months the posts stopped after about
20 went out, so the limit looks monthly, and December should open with room again. These seven fill Dec 1 to 7
(14 posts); Nov 30 is skipped because November's allowance is spent.
Instagram, Nov 1 to 10 (all under 300 reached, so noise): 87 to 128 reached, 3-second view rate 3 to 28%, average
watch 1.9 to 3.2 s. The best opener was again a surprising sourced statement (AG27 dye, 28%, 2 shares); the worst,
a label word (AG32, 3%). So this week leans on numbers and "don't" lines, and every topic comes from a page no
Reel has used yet: why-scalp-care-matters, how-many-hairs-a-day, how-fast-does-hair-grow, thin-hairline-styling,
how-to-tame-flyaways and stress-and-hair-shedding, plus dry scalp in season.
Facts come only from the RUNBOOK fact sheet and the Journal page map. "Hair loss" never appears on screen.
"""
from reels_r1 import caps, AAD

CC = "Cleveland Clinic"
BAD = "British Association of Dermatologists"

_AG37 = caps(
    "Cold out, and your scalp feels tight and itchy?\n\n"
    "The American Academy of Dermatology says low humidity and cold climates can dry the scalp, and some hair products "
    "dry and irritate it by stripping its oils.\n\n"
    "Cleveland Clinic suggests a humidifier, a gentle moisturizing shampoo and washing less often. A loss of moisture "
    "causes a dry scalp; excess oil causes dandruff.",
    "Save this for winter, and send it to a friend whose scalp itches every winter.",
    "Dry scalp or dandruff, and the habits that help a dry scalp, are in the first comment.")

_AG42 = caps(
    "Flyaways and static? Don't leave rinse-out conditioner in.\n\n"
    "The American Academy of Dermatology says rinse-out conditioner often contains detergent, so leaving it in, even "
    "with the spray-bottle trick, can damage hair. A leave-in conditioner can reduce frizz, static and flyaway strands.\n\n"
    "Use the smallest amount on damp hair, mid strands to ends, and keep it off your scalp. Fine, straight hair needs "
    "a lighter leave-in. Wash it out within a week.",
    "Save this for wash day, and send it to a friend fighting flyaways.",
    "How to tame flyaways on fine hair is in the first comment.")

_AG39 = caps(
    "Most people lose 30 to 150 hairs a day.\n\n"
    "That's from the British Association of Dermatologists, and new hairs replace them. Extra hair is most noticeable "
    "after washing or brushing, so compare a wash day with a wash day. The American Academy of Dermatology calls 50 to "
    "100 a day normal.\n\n"
    "A count shows a rough trend, but it can't tell you the cause. If shedding lasts past six months, see your "
    "doctor.",
    "Save this for wash day, and send it to a friend who counts the hairs in her brush.",
    "How many hairs a day is normal, and how to track shedding, is in the first comment.")

_AG41 = caps(
    "Thinner hairline? Try a fringe or a loose side part.\n\n"
    "Both fall forward and cover more of the hairline than hair pulled straight back. Keep it loose, with no pinning "
    "or tension at the edges. Colored hair spray, fiber powder, or a new cut or color also change the look.\n\n"
    "Moving your part changes where scalp shows but rarely gets to the cause, says the American Academy of "
    "Dermatology. If a style hurts, it says to change it right away. If your hairline keeps changing, see a "
    "dermatologist: it's never too early.",
    "Save this before your next haircut, and send it to a friend who styles around her hairline.",
    "Styling around a thinner hairline, and signs a style is too tight, are in the first comment.")

_AG38 = caps(
    "Flakes? Not shampooing often enough can cause them.\n\n"
    "The American Academy of Dermatology says dandruff is small pieces of dry skin flaking off the scalp. Flakes can "
    "come from not shampooing often enough, or from the wrong conditioner, oil or scalp moisturizer for your hair "
    "type. Regular washing usually helps mild dandruff.\n\n"
    "See a board-certified dermatologist if dandruff doesn't go away or is severe, or if changing your hair care doesn't help.",
    "Save this for wash day, and send it to a friend who's tired of flakes.",
    "Flakes, washing and why scalp care matters are in the first comment.")

_AG40 = caps(
    "Stuck at one length? Your ends may be breaking as fast as your hair grows.\n\n"
    "MedlinePlus says healthy hair grows about half an inch a month, so about 6 inches a year. Trims and broken ends "
    "take length away.\n\n"
    "The American Academy of Dermatology's habits help you keep length: conditioner after washing, a wide-tooth comb "
    "used gently, and less heat. They don't change how fast hair grows.",
    "Save this for your next trim, and send it to a friend growing out a cut.",
    "How fast hair grows, and why it gets stuck at one length, is in the first comment.")

_AG43 = caps(
    "Shedding now? Look back a few months.\n\n"
    "The British Association of Dermatologists says a stress shed can start around 3 months after the trigger. Lots of "
    "stress is a common trigger, says the American Academy of Dermatology: caring for a sick loved one, divorce, "
    "losing a job. If the stress stays, shedding can last longer.\n\n"
    "While it passes, the British Association of Dermatologists suggests avoiding harsh brushing, limiting heat tools "
    "and avoiding bleaching or relaxing. If it lasts past six months, see your doctor.",
    "Save this, and send it to a friend who's had a hard year.",
    "Hair shedding after stress, and what to do while it passes, is in the first comment.")

REELS = [
 dict(id="AG37", audio="2271125906413476", pillar="scalp-care", kicker="Dry scalp season", field="espresso", page="/blogs/journal/scalp-serum-for-dry-scalp",
      scenes=[
        dict(t="hook", lines=["Cold out?", "Scalp tight", "and <mark>itchy</mark>?"], sub="Cold, dry air can dry your&nbsp;scalp."),
        dict(t="say", title="Cold climates and low <mark>humidity</mark> can dry the&nbsp;scalp.", source=AAD),
        dict(t="checks", title="What can&nbsp;help", items=[
            "A&nbsp;humidifier.", "A gentle, moisturizing&nbsp;shampoo.", "Washing less&nbsp;often."], source=CC),
        dict(t="say", label="Check your products", title="Some hair products <mark>strip</mark> the scalp&#39;s&nbsp;oils.",
             body="That can dry and irritate&nbsp;it.", source=AAD),
        dict(t="say", label="Dry scalp or dandruff?", title="Dry scalp: lost <mark>moisture</mark>.", body="Dandruff: excess&nbsp;oil.", source=CC),
        dict(t="cta", title="Save this for&nbsp;winter.", line="Send it to a friend whose scalp itches every&nbsp;winter.")],
      hashtags=["dryscalp", "itchyscalp", "winterhaircare", "scalpcare", "dryscalptips"],
      ig=_AG37[0], fb=_AG37[1], fb_comment="Dry scalp or dandruff? The difference, and dry scalp habits: {link}"),

 dict(id="AG42", audio="1326560949104401", pillar="routine", kicker="Flyaways", field="butter", page="/blogs/journal/how-to-tame-flyaways",
      scenes=[
        dict(t="hook", lines=["Flyaways?", "Don&#39;t leave", "<mark>rinse&#8209;out</mark>", "conditioner in."], sub="Use a leave&#8209;in instead. Here&#39;s&nbsp;how."),
        dict(t="say", title="Rinse&#8209;out conditioner often contains <mark>detergent</mark>.",
             body="Leaving it in can damage hair, even in a spray&nbsp;bottle.", source=AAD),
        dict(t="say", title="A <mark>leave&#8209;in</mark> can reduce frizz, static and&nbsp;flyaways.", source=AAD),
        dict(t="checks", title="How to use&nbsp;one", items=[
            "The smallest amount, on damp&nbsp;hair.", "Mid strands to ends. Off the&nbsp;scalp.", "Wash it out within a&nbsp;week."],
             source=AAD),
        dict(t="say", label="Fine, straight hair?", title="Choose a <mark>lighter</mark> leave&#8209;in.", source=AAD),
        dict(t="cta", title="Save this for wash&nbsp;day.", line="Send it to a friend fighting&nbsp;flyaways.")],
      hashtags=["flyaways", "statichair", "leaveinconditioner", "finehair", "haircaretips"],
      ig=_AG42[0], fb=_AG42[1], fb_comment="How to tame flyaways on fine hair: {link}"),

 dict(id="AG39", audio="1579921342191993", pillar="shedding", kicker="Shedding", field="espresso", page="/blogs/journal/how-many-hairs-a-day",
      scenes=[
        dict(t="hook", lines=["Most people lose", "<mark>30 to 150</mark>", "hairs a day."], sub="And wash day can look like more. Here&#39;s&nbsp;why."),
        dict(t="big", label="Most people lose", num="30&#8209;150", caption="scalp hairs a day. New hairs replace&nbsp;them.", capsize=72, source=BAD),
        dict(t="say", label="Why wash day looks worse", title="Extra hair shows most after washing or&nbsp;<mark>brushing</mark>.", source=BAD),
        dict(t="say", title="Compare a wash day with a <mark>wash</mark> day.", body="A count shows a rough trend. It can&#39;t tell you the&nbsp;cause."),
        dict(t="say", label="Shedding past six months?", title="See your&nbsp;<mark>doctor</mark>.", source=BAD),
        dict(t="cta", title="Save this for wash&nbsp;day.", line="Send it to a friend who counts the hairs in her&nbsp;brush.")],
      hashtags=["hairshedding", "hairfall", "washday", "hairfacts", "haircaretips"],
      ig=_AG39[0], fb=_AG39[1], fb_comment="How many hairs a day is normal, and how to track shedding: {link}"),

 dict(id="AG41", audio="592271352837708", pillar="thinning", kicker="Thinner hairline", field="butter", page="/blogs/journal/thin-hairline-styling",
      scenes=[
        dict(t="hook", lines=["Thinner", "hairline?", "Try a <mark>fringe</mark>."], sub="Or a loose side part. Here&#39;s&nbsp;why."),
        dict(t="vs", title="What covers more&nbsp;hairline", left=["Pulled straight&nbsp;back", "Covers&nbsp;less."],
             right=["Fringe or side&nbsp;part", "Falls forward. Covers&nbsp;more."]),
        dict(t="say", title="Keep it loose. No pinning or <mark>tension</mark> at the&nbsp;edges."),
        dict(t="checks", title="Other ways to change the&nbsp;look", items=["Colored hair&nbsp;spray.", "Fiber&nbsp;powder.", "A new cut or&nbsp;color."]),
        dict(t="say", label="Worth knowing", title="A new part changes where scalp shows. It rarely reaches the&nbsp;<mark>cause</mark>.", source=AAD),
        dict(t="cta", title="Save this before your next&nbsp;haircut.", line="Send it to a friend who styles around her&nbsp;hairline.")],
      hashtags=["thinhair", "hairstylesforthinhair", "thinhairtips", "finehair", "haircareover40"],
      ig=_AG41[0], fb=_AG41[1], fb_comment="Styling around a thinner hairline, and signs a style is too tight: {link}"),

 dict(id="AG38", audio="1033455569449469", pillar="scalp-care", kicker="Flakes", field="espresso", page="/blogs/journal/why-scalp-care-matters",
      scenes=[
        dict(t="hook", lines=["Flakes?", "Not shampooing", "<mark>often</mark> enough?"], sub="That can cause them, dermatologists&nbsp;say."),
        dict(t="say", title="Dandruff is small pieces of dry skin <mark>flaking</mark>&nbsp;off.", source=AAD),
        dict(t="checks", title="Flakes can come&nbsp;from", items=[
            "Not shampooing often&nbsp;enough.", "The wrong conditioner, oil or scalp moisturizer for your hair&nbsp;type."],
             source=AAD),
        dict(t="say", title="Regular washing usually helps mild&nbsp;<mark>dandruff</mark>.", source=AAD),
        dict(t="checks", title="See a dermatologist&nbsp;if", items=[
            "Dandruff doesn&#39;t go&nbsp;away.", "It&#39;s&nbsp;severe.", "Changing your hair care doesn&#39;t&nbsp;help."], source=AAD),
        dict(t="cta", title="Save this for wash&nbsp;day.", line="Send it to a friend who&#39;s tired of&nbsp;flakes.")],
      hashtags=["dandruff", "flakyscalp", "scalpcare", "washday", "haircaretips"],
      ig=_AG38[0], fb=_AG38[1], fb_comment="Flakes, washing and why scalp care matters: {link}"),

 dict(id="AG40", audio="1386811643506297", pillar="habits", kicker="Growing it out", field="butter", page="/blogs/journal/how-fast-does-hair-grow",
      scenes=[
        dict(t="hook", lines=["Stuck at", "one <mark>length</mark>?"], sub="Your ends may be breaking as fast as it&nbsp;grows."),
        dict(t="say", title="Healthy hair grows about half an inch a&nbsp;<mark>month</mark>.", body="At that rate, about 6 inches in a&nbsp;year.", source="MedlinePlus"),
        dict(t="say", title="Broken ends and trims take length&nbsp;<mark>away</mark>."),
        dict(t="checks", title="Habits that help keep&nbsp;length", items=[
            "Conditioner after&nbsp;washing.", "A wide&#8209;tooth comb, used&nbsp;gently.", "Less&nbsp;heat."], source=AAD),
        dict(t="say", title="They don&#39;t make hair grow&nbsp;<mark>faster</mark>.", body="They help you keep what&nbsp;grows."),
        dict(t="cta", title="Save this before your next&nbsp;trim.", line="Send it to a friend growing out a&nbsp;cut.")],
      hashtags=["growingouthair", "hairlength", "hairbreakage", "haircaretips", "haircareroutine"],
      ig=_AG40[0], fb=_AG40[1], fb_comment="How fast does hair grow, and why it gets stuck at one length: {link}"),

 dict(id="AG43", audio="2477944699150252", pillar="shedding", kicker="Stress and shedding", field="espresso", page="/blogs/journal/stress-and-hair-shedding",
      scenes=[
        dict(t="hook", lines=["Shedding now?", "Look back", "<mark>a few</mark> months."], sub="A stress shed often shows up&nbsp;later."),
        dict(t="big", label="A stress shed can start around", num="3", caption="months after the&nbsp;trigger.", capsize=76, source=BAD),
        dict(t="checks", title="Common stress&nbsp;triggers", items=["Caring for a sick loved&nbsp;one.", "Divorce.", "Losing a&nbsp;job."], source=AAD),
        dict(t="say", label="If the stress stays", title="The shed can last&nbsp;<mark>longer</mark>.", source=AAD),
        dict(t="checks", title="While it&nbsp;passes", items=["No harsh&nbsp;brushing.", "Less heat&nbsp;styling.", "Skip bleaching or&nbsp;relaxing."], source=BAD),
        dict(t="cta", title="Save&nbsp;this.", line="Send it to a friend who&#39;s had a hard&nbsp;year.")],
      hashtags=["hairshedding", "stressshedding", "hairfall", "telogeneffluvium", "haircaretips"],
      ig=_AG43[0], fb=_AG43[1], fb_comment="Hair shedding after stress, and what to do while it passes: {link}"),
]
