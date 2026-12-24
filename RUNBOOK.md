# Aftergrow Pinterest runbook

This repository runs Aftergrow's Pinterest without manual work. A Claude scheduled task follows this file every Monday and Thursday at 9:43 AM Eastern, after the Meta run (8:47 AM) has pushed. George, the founder, makes the final calls and reads a five-line report after each run. Anything that needs his decision goes in line 4 of the report. Never guess on his behalf.

Pinterest account: **getaftergrow**. Tailwind account ID: **1658425**. Use no other account.

**Status, Oct 23, 2026:** Pinterest is **live**. The Oct 11 block has lifted: canary C01 published on Oct 23 with its link intact, after Pinterest's Shopify catalog sync published 6 product pins on Oct 22. Probation runs to Nov 6 (`autopilot.py` keeps the queue short). The Tailwind plan is active again: on Oct 26, 2026 `list_subscriptions` showed no pending cancellation (it had been cancelled to end Nov 11). If a cancellation shows again, put it in line 4. Instagram and Facebook still run from **META.md**, which uses this file's **Fact sheet** and **Journal page map**, so keep them current.

## What is here

| Path | What it is |
|---|---|
| `status.json` | The mode, `live` or `blocked` (Pinterest is rejecting our links), plus canary attempts and the appeal status. |
| `queue.json` / `queue.csv` | Every pin and its order, board, board ID, title, description, link (UTM tagged) and alt text. Also its status (`ready`, `scheduled`, `posted`), Tailwind post ID and history. This is the single source of truth. |
| `boards.json` | The 8 boards, their descriptions and Tailwind board IDs. |
| `pins/` | Finished pins, 2000 x 3000 PNG, served publicly so Tailwind can fetch them. |
| `engine/autopilot.py` | Decides and records. It keeps `queue.json` and `status.json` in step with Tailwind. Every Tailwind action in this runbook goes through it. |
| `engine/queue_build.py` | Validates all copy, image text, links and boards, then orders the ready pins. |
| `engine/pinengine.py`, `engine/batch2.py` | The pin engine: brand fonts, exact palette, The Part symbol, 25 layouts, headless Chromium. |
| `log.json` | Every scheduling, failure, pause and appeal update, with times. |

`AP` below means `python3 -I engine/autopilot.py .`

## Start of every run, in this order

1. **Get the repo.** Call `add_repo` (owner `domin8commerce`, repo `aftergrow`, access `push`), run the clone command it returns, then call `register_repo_root`. Then `cd aftergrow && (cd engine && npm install)` to fetch the brand fonts (Chromium is preinstalled).
2. **Validate.** Run `python3 -I engine/queue_build.py .`. It must print `problems: none`. If it doesn't, fix the problem (or stop and report it) before touching Tailwind.
3. **Reconcile with Tailwind.** Call `list_posts` (status `queued`, limit 100), save the raw JSON response to `/tmp/queued.json`, and run `AP reconcile /tmp/queued.json`. Then act on every line it prints:
   - **`RESOLVE <ID>`.** `get_post` that post, then:
     - `sent`: `AP resolve <ID> sent`
     - `failed`: `AP resolve <ID> failed "<failureReason>: <failureMessage>"`
     - `deleted`: `AP resolve <ID> deleted`
     - still `queued`: `delete_post` it, then `AP resolve <ID> missed`
   - **`MISSED <ID>`.** `delete_post` that post, then `AP resolve <ID> missed`.
   - **`UNKNOWN` or `DUPLICATE`.** Follow the printed instruction. If unsure, stop and report.
   - **"SWITCHED TO BLOCKED"** (printed by a resolve). Delete every other queued post with `delete_post` and run `AP resolve <ID> deleted` for each. Keep none of them.
4. **Read the plan.** Run `AP status`. It prints the mode and exactly what to do next.
5. **Push.** Commit and push whatever changed.

Then do **Blocked mode** or **The weekly loop**, depending on the mode.

## Blocked mode

Pinterest blocked getaftergrow.com as spam on the first pin (Oct 11, 2026). The domain was registered Sept 30, 2026, and brand-new claimed domains were hit by the same block in Sept and Oct 2026. Only George can appeal, because it needs his Pinterest login. The form link is in `status.json`.

**Canaries.** A canary is one real pin used to test whether the block has lifted. There is at most one queued at a time, and at most 2 attempts in any 7 days. An attempt is a canary whose publish time passed; a deleted or missed canary doesn't count. Repeated blocked links look like spam and put the account at risk, so `autopilot.py` enforces these limits. Don't work around them. If George says Pinterest approved the appeal, run `AP appeal approved`; the next run then tests at once.

1. **If `status` says "schedule one canary":**
   - Run `AP next-canary`. It picks a ready pin that has never been blocked, on a page not yet tried in this block, and prints its `create_post` payload.
   - Call `create_post` with exactly that payload.
   - Run `AP scheduled <ID> <postId> <sendAt>` with the values `create_post` returned.
   - Schedule nothing else.
2. **Build inventory, don't schedule it.** If fewer than 42 pins are ready, make up to 10 new pins (see **Make** and the **Quality gate**), within the cap of 8 pins per landing page. Push them.
3. **Report.** Line 4 carries the appeal:
   - `appeal.filed_on` is empty: "File the Pinterest appeal (link in status.json) and tell Claude when it's filed." When George confirms, run `AP appeal filed <date>`.
   - Filed 7+ days ago and still blocked: "Reply to Pinterest's email and ask for a human review. Mention the domain is new and claimed through the Pinterest app for Shopify."
   - Never ask him to file a second appeal the same week.

### Paused after a denied appeal (since Oct 11, 2026)

Pinterest denied the appeal about 4 hours after George filed it. The reply was automated (pinbot@legal.pinterest.com). Testing again before something changes would only add blocked attempts, so the system is paused:
- No canaries before `retest_after` in `status.json` (`autopilot.py` enforces this).
- The Monday and Thursday runs are off. One check-in runs Nov 9, 2026, the day before Tailwind renews. It reminds George to re-appeal (the text is `reappeal_text` in `status.json`), reports the Tailwind plan and credits, and schedules nothing.
- What George can change meanwhile is listed in `reappeal_checklist` in `status.json`.

### Restart (George says Pinterest approved the domain)

1. Run `AP appeal approved`, then `AP status`. It allows a canary at once.
2. Do **Blocked mode** step 1: the canary.
3. Re-arm the scheduled task with `update_trigger`. Use the cron and prompt in `autopilot_prompt.md`.
4. When a run finds the canary published, it does **Release**.

### Release (the canary published)

`AP resolve <ID> sent` prints "BLOCK LIFTED" and switches the mode to `live`, with 14 days of probation.

1. Run `AP status`. It prints how many pins to schedule now. During probation it only covers until a day after the next run, so a new block would cost a few failed pins at most.
2. Run `AP next-batch <N>`. It prints one `create_post` payload per line, in queue order, and skips any pin whose image isn't reachable yet.
3. Call `create_post` for each, **one call at a time, in the printed order**. After each one, run `AP scheduled <ID> <postId> <sendAt>`.
4. Confirm with `list_posts` (status `queued`), then commit and push.

## The weekly loop (live mode)

1. **Start of every run.** Done above. Reconcile catches everything that published or failed.
2. **Learn** (Mondays only, once 21+ pins have been live 21+ days).
   - Pull `list_top_pins` with `contentType: ORGANIC` over the last 90 days, three times: by `SAVE`, by `OUTBOUND_CLICK` and by `IMPRESSION`.
   - Use `get_pin_analytics` (the Pinterest pin ID, not the Tailwind post ID) for any pin you need full numbers on.
   - Match pins to queue rows by `utm_content` in the link.
   - **ID clash (found 2026-11-12):** older product pins on board 1108448595728361281 (not one of our 8, not in `queue.json`) use `utm_content` P01 to P09 with `utm_campaign=product` and `/products/scalp-serum` links. Batch 8 also uses P01 to P10, on Journal links. Match P-pins by `utm_content` and path together. Batches since: Q, R, S (2026-11-23), T (2026-11-26), U (2026-11-30; U07 dropped at fact-check, so there is no U07), V (2026-12-03, V01 to V06), W (2026-12-07, W01 to W08), X (2026-12-10, X01 to X08), Y (2026-12-14, Y01 to Y08), Z (2026-12-17, Z01 to Z08), AA (2026-12-21, AA01 to AA08, plus variants R04b and Q04b). AB (2026-12-24, AB01 to AB08, plus variant Q04c). Next batch: AC01. **Winners (first Learn pass, 2026-12-21, organic, Sep 23 to Dec 20):** R04 (714 impressions, 7 saves, 0.98%) and Q04 (176, 3 saves, 1.7%), both Head spa at home; each got one variant (R04b, Q04b) on Dec 21; Q04c followed Dec 24. R04 has no variant left: its page is at 7 of 8 and every angle on it is live, so its last variants wait for a new page on the same idea. Q04 has one more due by Jan 4. H02 (1,150 impressions, 5 saves) links /pages/ingredients, which is at its cap, so it gets no variant until the cap or a new page allows.
3. **Decide** with the rules in **The reload engine** below.
4. **Make** new pins (see **Make**). Stop at 10 per run; quality beats volume.
5. **Quality gate** on every new pin. If a pin fails, it doesn't ship.
6. **Push the pins first.** Commit and push `pins/` and `engine/`. `next-batch` checks every image URL and skips any that isn't live yet.
7. **Schedule.** Run `AP status` for the number, then `AP next-batch <N>`. Call `create_post` once per pin, in order, and run `AP scheduled ...` after each.
8. **Commit and push** `queue.json`, `queue.csv`, `status.json` and `log.json`.
9. **Report** to George in five lines (format at the bottom).

## The reload engine: what keeps the machine fed, and why

### What the data says, and what we do about it

- **Pinterest is a hits business.** In Tailwind's 2025 study of about 1.2 million Pins from 17,000+ accounts, the top 1% of Pins drove over 50% of impressions and clicks on Pins from the last 90 days. The bottom 80% drove under 10%. **So we find the few winners and multiply them.** We don't spread effort evenly.
- **Fresh designs drive the traffic.** In the same study, over 90% of traffic to brand websites came from original Pins (Creates), not re-saves. **So spare credits go to new designs of proven ideas, not to re-pinning one image to many boards.**
- **Pins compound slowly.** Winning Pins in that study averaged 18 new saves when under 90 days old, 44 at 90 days to 1 year, and 68 at 1 to 2 years. Engagement peaked between years one and two. **So we judge early pins on rates, not totals, and never delete a published pin for underperforming.**
- **Pace.** Tailwind's guidance is 3 to 5 Pins a day for new accounts and 5 to 10 after 6 months. It also recommends 3 to 5 different designs per URL, each aimed at a different keyword.

### Decision rules

- **Readable pin:** at least 500 impressions, or live at least 30 days. Only judge readable pins.
- **Save rate** = saves / impressions. **Outbound click rate** = outbound clicks / impressions.
- **Winner:** a readable pin in the top 20% by save rate or by outbound click rate, with at least 3 saves or 3 outbound clicks. Below that floor it's luck.
- **Each winner gets 3 fresh variants** over the next 2 weeks, never more than 2 variants of one pin in any 7 days.
- **Board review every 4 weeks:**
  - A board with 15+ readable pins and zero saves gets no new pins for 4 weeks. Its share moves to the best board.
  - A board whose save rate is at least 1.5 times the account median gets 1 extra pin in every 10.
- **70 / 30.** 70% of new pins exploit: variants of winners and the best boards. 30% explore: new keywords from the bank below, new layouts and trend tests.
- **Before there is data** (first 30 live days): ship the planned queue, plus keyword-coverage variants (different keywords for the same page).

### Variant recipe

- **Keep:** the landing page (same URL, new `utm_content` ID such as `A01b`), the facts and the board.
- **Change at least 3 of:**
  - the headline angle (a new long-tail keyword in the first 40 characters of the title)
  - the layout
  - the field color
  - the hook type (number, question, myth vs. fact, checklist or timeline)
  - the wording of the title and description
- **Never** ship a recolor of the same headline. Tailwind warns against posting many near-identical Pins in one week.

### Trend layer (first run of each month)

- **Pull Pinterest's own search data, not press releases.** Load the Composio tools (ToolSearch "composio", then COMPOSIO_SEARCH_TOOLS for "pinterest keyword trends"). Run `PINTEREST_GET_KEYWORD_TRENDS` with the parameters in `research/README.md` (US, female, ages 35-44 to 55-64, normalized, demographics on). Run it twice for the board clusters below, once with `trend_type: monthly` and once with `growing`. Save the rows as `research/pinterest-trends-YYYY-MM-DD.csv` and compare them with the last file.
- **Explore pins.** Make up to 4 a month for rising terms. A term qualifies when it's up year over year or month over month, at least 45% of its searchers are 35 to 64, and it fits a board, a live page and the fact sheet.
- **If Composio isn't available in the run,** say so in line 4 of the report and use Pinterest's newsroom trend reports instead.
- **Openings in the Oct 23, 2026 data:**
  - "fine thin hair over 50" +2,500%
  - "haircuts for thinning hair" +100%
  - "rosemary water for hair" +400%
  - "itchy scalp" +70%
  - "head spa" +20%
  - "peptides for women" +400%. Most of these searches are about injectable peptides; only ingredient education fits us.
- **Rosemary.** It's in our formula, so the rosemary cluster is a trend we can honestly own. The scalp-serum-or-scalp-oil page allows no claims about what rosemary does for hair. A full cluster needs a dedicated Journal article (see Backlog).
- **Banned words.** The brand book bans "treatment" and "detox". Only George can change that.
- **Dec 3, 2026 pull** (`research/pinterest-trends-2026-12-03.csv`): "best haircut for thin fine hair" +3,500% YoY (56% aged 35 to 64), "updos for fine thin hair" +200% (62%), "thin hair fringe" +70% YoY and +30% MoM (61%), "short bob thin fine hair" +300% (66%), "fine thin hair over 50" +300%, "itchy scalp" +100% (56%, peaks February), "rosemary water for hair" +300%. Cut names and updos still need a page that states them, and the fringe angle's page (`thin-hairline-styling`) is at its cap. The scalp `growing` query returned no rows.
- **Mined out (Dec 3, 2026):** every remaining angle on the dry scalp pages (`scalp-serum-for-dry-scalp`, `why-is-my-hair-so-dry`, `can-dry-scalp-cause-hair-loss`, `why-scalp-care-matters`) repeats a pin already live (J04, K04, S07, U08, T07). Dry scalp needs a new article to keep publishing through its January to February peak. **Dec 10, 2026:** no new Journal articles since Nov 26; batch X drew on lightly used pages (oily-scalp-dry-hair, why-is-my-hair-so-dry, breakage-or-shedding, fragrance-free-hair-routine, how-to-use-a-scalp-serum). **Dec 17, 2026:** verified `scalp-serum-tingle`, `homemade-hair-serum` and `hair-shedding-after-covid` for batch Z; `hair-shedding-after-an-operation` was read and left out (it links the weight-loss surgery article). Still unverified: `vitamins-in-hair-serums`, `scalp-serum-thick-hair`, `scalp-serum-gift` (published Dec 13), `peptide-hair-treatment-or-scalp-serum` and the product-question articles. **Dec 14, 2026:** verified `hyaluronic-acid-hair-serum`, `niacinamide-for-scalp`, `daily-scalp-routine-habit` and `hair-growth-cycle` for batch Y; still unverified include `hair-shedding-after-covid`, `hair-shedding-after-an-operation` (check for weight-loss content), `vitamins-in-hair-serums`, `homemade-hair-serum`, `scalp-serum-thick-hair`, `scalp-serum-gift`, `peptide-hair-treatment-or-scalp-serum`. As of Dec 10, fourteen published articles were still not verified for `LIVE_PAGES` (for example `hair-growth-cycle`, `hair-shedding-after-covid`, `hair-shedding-after-an-operation`, `vitamins-in-hair-serums`, `hyaluronic-acid-hair-serum`, `homemade-hair-serum`, `daily-scalp-routine-habit`); verifying them is the next source of Thinning hair, Head spa and ingredient pins. Check each for weight-loss content first. **Mined out (Dec 7, 2026):** after batch W, `how-fast-does-hair-grow`, `sun-protection-hair-scalp`, `how-to-tame-flyaways`, `color-treated-hair-care` and `why-has-my-hair-texture-changed` have no unused angle left either. The haircut, hairstyle, over-50 and dry scalp boards now depend on new articles.
- **Seasonal.** Publish 45 to 60 days before each peak. Peaks are taken from the Oct 23 data:
  - Dry and itchy scalp peaks January to February: publish from now through February.
  - "Hairstyles for thin hair" peaks in November: publish now.
  - "Head spa" and "scalp massage" peak in January: publish from mid-November.
  - New Year hair routine: from mid-November.
  - Postpartum searches peak in March, but they come from 25 to 34 year olds (see Boards).

### Pace and credits

The Tailwind plan gives 300 credits a month. One credit is one pin to one board. The next reset is Nov 10, 2026. Plan as if unused credits don't carry over. Deleting a queued post doesn't refund its credit.

| Phase | Pins a day | Credits a month | Share of plan |
|---|---|---|---|
| Launch, first 30 live days | 3 | ~91 | 30% |
| After 30 live days, if save rate holds and 14 days are queued | 5 | ~152 | 51% |
| After 6 months | 8 to 10 | ~243 to 300 | 81 to 100% |

- **To raise the pace,** change `PACE` in `engine/autopilot.py`, then add timeslots with `create_timeslot` (afternoons and evenings, never two within an hour).
- **Re-saves** (`intervalBoards`) are allowed only for proven winners, to the second most relevant board, 7+ days apart. They get at most 10% of monthly credits.
- **Monthly board audit:** once boards have 10+ pins, spend 1 credit per board on `get_board_keyword_relevance` for its main keyword.

### Landing pages are the fuel

Every pin needs a page that answers it.

**Since Oct 12, ten more Journal articles have gone up.** They aren't in `LIVE_PAGES` yet. Read each one through the Shopify connector (`graphql_query`: `articles(first: 1, query: "handle:<handle>") { nodes { title body publishedAt } }`), or with WebFetch when it isn't blocked by a permission prompt. Confirm it's published, has real content that answers the pin, and isn't about weight loss. Then add it to `LIVE_PAGES` and to the page map with its facts and the date. Never add `hair-shedding-timeline-and-care` (weight-loss surgery). The new articles, by the board they serve:
- Thinning hair: `is-my-hair-thinning`
- Dry scalp care: `can-dry-scalp-cause-hair-loss`
- Head spa at home: `how-to-clean-your-scalp` and `why-is-my-hair-greasy`
- Fine thin hair over 50: `simple-hair-care-routine` and `color-treated-hair-care`
- Hair care ingredients: `vitamins-in-hair-serums`, `hyaluronic-acid-hair-serum` and `homemade-hair-serum`

**The highest-demand topics still have no page:** best haircuts for thin hair, hairstyles for thinning hair, and fine thin hair over 50. Ask George for those three articles first (line 4).

As of Oct 11, 2026 there were 21 live pages: 5 site pages and 16 Journal articles. The first 34 pins use only 7 of them, and `queue_build.py` caps each page at 8 pins. **The next pins come from the Journal page map below.** Each new Journal article opens a new keyword cluster and 5 to 10 more pins. When the map runs low, ask George for the next article from the Backlog in line 4 of the report.

## Journal page map (what to make next)

Each page below loads with real, sourced content. The facts listed for a page are on that page, so pins may state them; that adds to the **Fact sheet**. **Pick angles in this order (Oct 23 data):**
1. The empty high-demand boards: Haircuts for thin hair and Hairstyles for thin hair, from `make-hair-look-thicker`.
2. Dry scalp care while it's in season (now through February), from `can-dry-scalp-cause-hair-loss`, `scalp-serum-for-dry-scalp` and `why-is-my-hair-so-dry`.
3. Fine thin hair over 50.
4. The rest.

Never put "hair loss" in a title or on an image (descriptions only). Never say "treatment" or "detox" (brand book).

| Page (`/blogs/journal/...`) | Board | Searches | Pin angles | Facts on the page |
|---|---|---|---|---|
| `hair-shedding-vs-hair-loss` | Thinning hair | hair shedding vs hair loss (descriptions), is my hair shedding or falling out | 1. Shedding or something more: the difference (split). 2. Why only a dermatologist can tell (checklist). 3. Myths about shedding (held idea A09). | Shedding: hairs fall out at the end of their resting phase. 50 to 100 a day is normal (AAD). Excessive shedding often stops on its own as the body readjusts (AAD). A dermatologist can tell which you have, and some people have both. For 1 in 3 people diagnosed with telogen effluvium, no cause is found (BAD). |
| `why-is-my-hair-falling-out` | Thinning hair | why is my hair falling out, sudden hair shedding | 1. Why is my hair suddenly falling out? First steps (checklist). 2. All over or in patches: what the pattern says. | Often a shed that starts a few months after a big event. A shed usually comes from all over the scalp (BAD); round patches point to another cause. Don't stop a medicine on your own. A blood test can show whether you're low in a nutrient. See a dermatologist if shedding is sudden, patchy or lasts more than six months. |
| `breakage-or-shedding` | Thinning hair | hair breakage vs shedding, white bulb on hair | 1. Breakage or shedding? Check the end of the hair (strand). 2. Habits that cause breakage (list). 3. "100 strokes a day" is a myth. | A shed hair is usually full length with a small white bulb at the root. A broken hair has no bulb and is usually shorter. Damaged hair is fragile, so it tends to break (AAD). Hot tools once a week or less (AAD). 100 strokes a day is a myth (AAD). |
| `make-hair-look-thicker` | Haircuts for thin hair, Hairstyles for thin hair, Fine thin hair over 50 | haircuts for thinning hair (+100%), thin hair haircuts, hairstyles for thinning hair, fine thin hair over 50 (+2,500%), hair toppers for thinning hair | 1. Haircuts for thin hair: a shorter cut or layers (Cleveland Clinic). 2. What to ask your stylist when hair is thinning: color at a salon that specializes in it, one service at a time, longer between touch-ups, a style that doesn't pull. 3. Hairstyles for thinning hair: 5 swaps that look fuller (loose styles with covered bands, lowest heat, a volume shampoo, conditioner on the ends, colored spray at the part). 4. Cover a wider part: colored hair spray, fiber powder, wigs and toppers (DermNet, NHS). 5. Hair color and thinning hair: dye adds volume to each strand (Cleveland Clinic). 6. Fine thin hair over 50: 4 changes that look fuller, plus the one sign to see a dermatologist. 7. "Thickening" on a label: look or growth? (held idea D03/D07 styling fits here too) | Cleveland Clinic: a shampoo that adds volume, without sulfate detergents; a shorter cut, layers or new styling techniques "may help hide hair loss" (on images say "may help thinning hair look fuller"); dye "can add volume to each strand, so hair seems fuller". AAD: thinning hair is fragile, so be gentle; a shampoo that helps hair hold moisture makes hair look fuller and thicker; products made for your hair type, such as fine hair; conditioner after every shampoo (fine or straight hair: the ends; dry or curly: the whole length); choose a style that doesn't pull or need long-hold products; wear hair loosely pulled back with covered bands; lowest blow-dryer heat or air dry, curling irons, flat irons and hot combs for special occasions; for thinning hair skip at-home color and go to a salon that specializes in it; stretch the time between touch-ups and book one service at a time; a widening part and a thinner ponytail are possible signs of female pattern hair loss, so see a board-certified dermatologist; hiding thinning with a new part or hairstyle rarely reaches the cause. DermNet: colored hair sprays cover thinning areas; hair bulking fiber powder and wigs are other options. NHS: synthetic wigs are easier to look after but can be itchy and hot; real-hair wigs look more natural but cost more. FDA: a claim to restore hair growth is a drug claim. Never name a specific cut (bob, lob, shag, pixie) as making hair look fuller until a page states it. |
| `why-is-my-hair-so-dry` | Dry scalp care | why is my hair so dry, dry hair tips, dry hair in winter | 1. Why is my hair so dry? Common causes. 2. Four changes that help dry hair. 3. Dry hair or dry scalp? | MedlinePlus suggests washing about once or twice a week for dry hair. Use conditioner after every wash. Air dry when you can. Rinse right after swimming. Silicones form a thin film around each strand (2025 review). If gentle care doesn't help, see a health care provider. Added 2026-11-05 (read through Shopify): Cleveland Clinic says oil production typically drops with age, especially after menopause, and older adults may need to wash less often; for fine, straight hair over 50, conditioner on the ends and a small amount of any leave-on product (the leave-on point is from a 2015 hair cosmetics review). Dry hair (dry, rough or dull lengths) and a dry scalp (dry, tight or flaky skin) are different problems with different fixes; oily roots with dry ends is both at once. Added 2026-12-10: curly and coarse hair tend to be drier (Cleveland Clinic); for coarse or curly hair, condition the whole length after every wash and comb thick, curly hair in the shower before rinsing out conditioner (AAD); this is not advice for fine, straight hair (X02). Silicones (2025 review): thin film around each strand, cut friction when combing and styling, help hair hold moisture, add shine, barrier against humidity that helps control frizz; dimethicone can build up, clarify now and then (X04). |
| `oily-scalp-dry-hair` | Head spa at home | oily scalp dry hair, oily roots dry ends | 1. Oily roots, dry ends: shampoo the scalp, condition the ends (held idea F02). 2. Dry shampoo: three dermatologist rules. | Wash as often as your scalp needs, even every day. Shampoo on the scalp only. Conditioner on the scalp can make it greasy (Cleveland Clinic). Dry shampoo doesn't clean hair; wash after one or two uses (AAD). Too much leaves hair dry, stiff and gritty. Stop if you get itching or burning. Added 2026-12-10 (read through Shopify): dry shampoo has particles that absorb oil (AAD); using only dry shampoo and skipping shampoo and water could lead to seborrheic dermatitis, an itchy, scaly rash (AAD) (X01); shampooing just your roots cleans the scalp, removes excess oil and keeps ends from getting too dry and breaking (Cleveland Clinic); let the rinse flow through the lengths, don't rub it in (AAD) (X03). |
| `types-of-scalp-treatments` | Head spa at home | scalp scrub (trend +31%), scalp oil, scalp care products | 1. Serum, scrub, mask or oil: which does what (grid). 2. How to use a scalp scrub gently. 3. Hair oiling, the careful way. | A scrub removes dead skin cells and rinses off. Exfoliate with small circular motions for about 30 seconds, then rinse with lukewarm water (AAD). Cleveland Clinic advises against oil directly on the scalp. For oil: dry hair, a pea-sized amount, middle to ends, 20 minutes to an hour, then wash out. |
| `scalp-serum-or-scalp-oil` | Hair care ingredients | rosemary water for hair (trend +269%), rosemary oil, essential oils for scalp | 1. Rosemary extract, oil or water: what's the difference? 2. Essential oils on your scalp: three things to know. 3. Serum or oil: four things to compare on the label. | Rosemary extract in a finished product is one ingredient in a set formula, with directions and warnings on the label. Essential oils evaporate easily (DermNet), and some can cause an allergic skin reaction; don't put neat, undiluted oils on skin. Whoever makes a cosmetic, including at home, is responsible for its safety (FDA). Throw out cosmetics that change color or smell. Compare base, finish, where it goes and directions. **No claims about what rosemary does for hair.** |
| `fragrance-free-hair-routine` | Hair care ingredients | fragrance free hair care, fragrance free shampoo | 1. Switch to fragrance-free in five steps. 2. Fragrance-free isn't irritation-free. | Check the list for Fragrance, Parfum or Perfume. A fragrance-free product can still irritate or contain an allergen. Front-label words aren't a safety standard. Change one product at a time. Stop any product that gives a rash, redness or burn (FDA). The FDA groups common cosmetic allergens into five groups. Added 2026-12-10: switch steps on the page: list what you use now, change one at a time, use up what doesn't bother you, read each new label, note the date you start each (X06). AAD: where a rash appears is often the biggest clue; a rash on the side of the face can be a reaction to shampoo or conditioner, keep them from running down your face when you rinse; an itchy rash that won't go or keeps coming back, see a dermatologist (X08). |
| `natural-scalp-serum` | Hair care ingredients | natural hair products, organic hair care, clean hair care | 1. "Natural" vs "organic" on a hair label: what the words mean. 2. Is natural always gentler? | The FDA says an ingredient's source doesn't decide its safety. USDA "Organic": at least 95% organically produced ingredients, not counting water and salt. "Made with organic ingredients": at least 70%, and the front can name up to three. "Natural" has no rule. |
| `scalp-serum-or-hair-supplement` | Hair care ingredients | hair vitamins, biotin | 1. Taking biotin? Tell your doctor before a blood test. 2. Questions to ask before a hair supplement (held idea F04). 3. Serum or supplement: format and routine (no prices, no brands). | The FDA doesn't approve dietary supplements before they're sold. Biotin can cause falsely high or low blood test results (FDA). Check the label for biotin (vitamin B7). Don't take supplements instead of prescription medicines (FDA). |
| `scalp-serum-for-dry-scalp` | Dry scalp care | dry scalp, dry scalp vs dandruff, itchy scalp, winter | 1. Dry scalp or dandruff? The one difference. 2. Dry scalp habits. 3. When an itchy scalp needs a dermatologist. | A loss of moisture causes a dry scalp; excess oil causes dandruff (Cleveland Clinic). Call a dermatologist for itching that won't stop, a red rash, or swollen, warm or painful skin. Choose fragrance-free and check the ingredient list (FDA). Leave-in conditioner goes on hair only (AAD). Keep showers to 5 to 10 minutes (AAD). Added 2026-11-23: low humidity and cold climates can dry the scalp (AAD); humidifier, gentle moisturizing shampoo, wash less often (Cleveland Clinic); some hair products dry and irritate the scalp by stripping oils (AAD); for dry skin in general, ask a dermatologist before itch-relief products, many can make dryness and itch worse (AAD) (S07, S08). |
| `can-dry-scalp-cause-hair-loss` (verified 2026-10-23 through the Shopify connector) | Dry scalp care | itchy scalp (+70%), dry scalp, dry scalp treatment diy (58% aged 35 to 64, peaks Jan-Feb) | 1. Dry, itchy scalp and shedding: what dermatologists say (no "hair loss" in the title or on the image). 2. Itchy scalp: 4 signs it's time to see a dermatologist (checklist). 3. Scratching an itchy scalp: what the AAD advises (short, smooth nails; remove scale gently; don't pick; air dry). 4. What an ordinary dry scalp looks like, and what it doesn't (itching and flakes only). | Neither the AAD nor the Cleveland Clinic dry scalp page says dryness on its own causes hair loss; both describe itching and flakes. Some conditions that look like a dry scalp at first can come with hair loss (scalp psoriasis, a fungal scalp infection). The AAD says even dandruff and a dry scalp can be tricky to tell apart without a dermatologist. Scratching hard, or using force to remove scale, can loosen hair (AAD). AAD tips: keep nails short and filed smooth; remove scale gently; don't pick; let hair air dry, because blow drying can dry the scalp more. **Fact-check 2026-11-30:** on the page these four tips are the AAD's tips for scalp psoriasis, not general dry-scalp advice; don't present them as general itchy or dry scalp tips (J01 and K03 already did, flagged to George). See a dermatologist if an itchy scalp isn't improving or comes with hair loss, a rash or pain; if skin becomes painful or swollen or drains fluid (a sign of infection, Cleveland Clinic); or if over-the-counter products don't help (AAD). |
| `is-my-hair-thinning` (verified 2026-11-02 through the Shopify connector) | Thinning hair | is my hair thinning, can you see your scalp through your hair | 1. Is my hair thinning? 4 checks (L05). 2. Why thinning is hard to judge by eye: keep wash timing, product, part and light the same. | Cleveland Clinic lists seeing scalp skin through your hair, a part on top that gets wider and tying up smaller ponytails among signs in women. AAD: a widening part and a thinner ponytail can be signs of female pattern hair loss, and other causes can look like it; hair receding near the temples. Shedding 50 to 100 hairs a day is normal (AAD). Compare with an earlier photo of the same view, not memory. A dermatologist can tell you the cause. NHS: see a GP before a commercial hair clinic. |
| `color-treated-hair-care` (verified 2026-11-02 through the Shopify connector) | Fine thin hair over 50, Head spa at home | hair color care, coloring thin hair | 1. 3 AAD color tips (L03). 2. Scalp rules for dye day (L02). 3. Sun and swimming for colored hair. | AAD: choose a dye within three shades of your natural color; darker is typically better than lighter; touch-ups every 8 to 10 weeks or longer in winter; one service at a time (perm or relax 2 weeks before color); conditioner after every shampoo; sun can make dyed hair weak, dry and brittle (wide-brimmed hat or leave-in with zinc oxide); swim cap, rinse right after, swimmers' shampoo. FDA: don't scratch or brush your scalp for three days before dyeing; don't dye an irritated, sunburned or damaged scalp; wear gloves, time it, rinse your scalp well; never mix dyes; wait 14 days after bleaching, relaxing or perming; you can react to a dye even if you've used it before. Added 2026-11-05: follow all label directions, including the skin test they describe. Not about age or fine hair specifically: say so when the board is Fine thin hair over 50. |
| `simple-hair-care-routine` (verified 2026-11-02 through the Shopify connector) | Fine thin hair over 50, Thinning hair | simple hair care routine, how often to wash fine hair | 1. Thin, fine hair: wash every 1 to 2 days (L04). 2. Don't brush straight hair wet (L06). 3. The routine in order: shampoo, condition, dry, detangle, scalp step, style. | AAD: wash based on how often hair gets dirty or oily; massage shampoo into the scalp; conditioner after every shampoo (ends if fine or straight); wrap or blot, don't rub; straight hair dry partway before a wide-tooth comb; curly hair comb in the shower before rinsing out conditioner; start at the ends; heat tools low or medium with a heat protectant, about once a week or less. Cleveland Clinic rough guide: thin, fine hair every one to two days; clarifying shampoo once or twice a month if you use many styling products. FDA: add one new product at a time. Added 2026-11-05: the scalp step is optional and goes on the way its label says. |
| `how-to-clean-your-scalp` (verified 2026-11-09 through the Shopify connector) | Head spa at home | how to clean your scalp, scalp buildup, smelly scalp, clarifying shampoo | 1. Smelly scalp: the most common cause is buildup (N05). 2. What builds up and what helps (grid). 3. Is dry shampoo enough? No (AAD). | AAD: shampoo on the scalp, not the whole length; leave-in conditioner on the scalp can cause build-up; straight hair and an oily scalp may want daily shampoo; dry, textured, curly or thick hair at least once every 2 to 3 weeks; wash after one or two dry shampoos; dry shampoo is not meant to replace washing; stop dry shampoo if the scalp itches or burns. Cleveland Clinic: conditioner on the scalp can make it greasy; the most common cause of a smelly scalp is a buildup of skin cells, sweat and sebum; clarifying shampoo one to two times a month if you use a lot of styling products; dry shampoo's cleansing power is only minimal; see a provider if a smelly scalp won't go away. The page discusses the word "detox": never use it on a pin (brand book). |
| `why-is-my-hair-greasy` (verified 2026-11-09 through the Shopify connector) | Head spa at home | why is my hair greasy, oily scalp, how often to wash greasy hair | 1. Why hair gets greasy so fast (N06). 2. Daily washing may be fine for straight hair (N07). 3. Roots greasier after a new leave-on product: 4 checks. | 2015 hair cosmetics review: fine, straight hair can transport sebum very well; leave-on products on untreated straight hair may give an oily look; a thick film of oil leaves hair looking oily and heavy. Cleveland Clinic: conditioner on the scalp can make it greasy; gels, hairspray, creams and serums can build up; oily scalps may wash daily if it bothers them; finer hair at least every other day; curly hair not daily; no need to wash daily for exercise; oil glands tend to get less active with age. 2021 review: daily washing left straight hair with a less oily shine and overcleaning concerns were unfounded in those studies (Asian people with straight or low-texture hair; unknown for very curly hair). AAD: wash after one or two dry shampoos. Seborrheic dermatitis signs: talk to a provider (Cleveland Clinic). |
| `how-to-tame-flyaways` (verified 2026-11-12 through the Shopify connector) | Hairstyles for thin hair, Thinning hair | how to tame flyaways, flyaways on fine hair, short hairs along part | 1. Flyaways on fine hair: leave-in steps (P01). 2. Don't leave rinse-off conditioner in (P02). 3. Short hairs along your part: broken or new (P07). 4. Leave-ins with "heat protectant" on the pack. | Short hairs along the part or hairline are often broken pieces or hairs that are still short; a mirror alone usually can't tell. AAD: damaged hair is fragile and tends to break; a leave-in conditioner can "diminish frizz, static, and flyaway strands"; rinse-off conditioner often contains detergent, so leaving it in (including the spray-bottle trick) can damage hair; leave-in on damp hair, smallest amount, mid strands to ends, keep it off the scalp (build-up could irritate it); fine, straight hair needs a lighter leave-in; wash a leave-in out within a week; some leave-ins protect from heat and the pack says "heat protectant"; see a dermatologist if breakage or unmanageable hair continues after rinse-out plus leave-in. MedlinePlus: most hairs grow for up to six years, then fall out and new hairs grow in. |
| `why-has-my-hair-texture-changed` (verified 2026-11-12 through the Shopify connector) | Fine thin hair over 50 | why has my hair texture changed, hair texture change with age, frizzy hair after 50 | 1. Strand width in women peaked near 40 in one study (P04). 2. 5 common causes (P05). 3. Curvier hair with age and frizz (P06). 4. Finer front hair after menopause (P08). 5. Gray hair is more easily damaged by weather and sun. | Common causes: age, hormones, heat styling, chemical services, a recent shed; see a dermatologist for patches, scaling, itching or pain. MedlinePlus: hormones, some medications and relaxers or perms can change hair; texture and thickness can change with age. 2018 review of hair aging: in the largest study it describes, strand diameter in women peaked near 40 then fell; one study found hair got curvier with age; frizz is neighboring hairs curving differently; women past menopause had finer front hair than women before menopause whatever their age, suggesting menopause hormones; gray hair is more easily damaged by weather and sunlight; the age changes start varies a lot. 2017 review: bleach weakens hair; chemically treated hair is drier. 2021 case series: a fringe of short new hairs at the front hairline after a shed. **Not for promotion:** the page names weight loss once (case series) and links the weight-loss surgery article. |
| `sun-protection-hair-scalp` (verified 2026-11-19 through the Shopify connector) | Hairstyles for thin hair, Fine thin hair over 50, Head spa at home, Hair care ingredients | sun protection for hair, scalp sunburn, part sunscreen | 1. Your part needs sun protection (R01). 2. Sunscreen on your part: where and when (R08). 3. Check your scalp in your monthly skin self-exam (R09). 4. Hair products with sun filters (R10). | Hair blocks some of the sun's rays, not all; more protection where you part and if hair is thin (Skin Cancer Foundation dermatologist). AAD: with thinning hair, sunscreen on the scalp or a wide-brimmed hat; sunscreen 30 or higher, water resistant, broad-spectrum; apply about 15 minutes before going out, reapply every two hours and after swimming or sweating; UV damage leaves hair dry, brittle, frizzy; light, blond and gray hair more at risk; chlorine strips the fats that coat hair; many leave-ins, sprays and powders include sun protection. Skin Cancer Foundation: a hat is probably the best scalp protection; apply sunscreen on dry hair, wherever hair parts, on thinning spots and all around the hairline; the dermatologist is cautious about sprays on wet hair before styling and thinks sunscreen on dry hair works better, using both may add protection; any face sunscreen works on the scalp; include the scalp in the monthly skin self-exam, look for anything new, changing or unusual, see a dermatologist soon if worried. Cleveland Clinic: fine and tightly coiled hair hit harder; dye and bleach make hair more vulnerable and sun fades color. Avoid all-caps SPF/UPF on pins (validator). |
| `why-scalp-care-matters` (verified 2026-11-19 through the Shopify connector) | Head spa at home, Dry scalp care | scalp care, flakes in hair, itchy scalp | 1. Flakes: not shampooing often enough can cause them (R03). 2. 4 scalp signs that show in your hair (R04). 3. Washing 5 to 6 times a week did no objective harm in one study (P&G co-authors: say "one study"). | AAD: dandruff is small pieces of dry skin flaking off the scalp; flakes can come from not shampooing often enough or the wrong conditioner, oil or scalp moisturizer for your hair type; wash regularly; wash based on how often hair gets dirty or oily (daily may suit straight hair with an oily scalp); shampoo on the scalp washes away built-up products, dead skin and excess oil; regular washing usually helps mild dandruff; rubbing shampoo into the length can damage hair; see a board-certified dermatologist if dandruff doesn't go away or is severe, if changing hair care doesn't help, or if worried about thinning. Punyani 2021: satisfaction peaked at 5 to 6 washes a week with no objective harm (three of five authors work for P&G). |
| `how-many-hairs-a-day` (verified 2026-11-19 through the Shopify connector) | Thinning hair | how many hairs a day is normal, hair shedding normal amount, tracking shedding | 1. Most people lose 30 to 150 hairs a day (R05). 2. Shedding can look heavier on wash day (R06). 3. What a shed count can't tell you (R07). 4. Signs a shed is settling. | AAD: 50 to 100 a day is normal; excessive shedding often stops on its own; a dermatologist can tell hair loss, excessive shedding or both apart (never put "hair loss" on an image); stopping a drug at once can cause serious side effects. BAD: most people lose 30 to 150 scalp hairs a day; new hairs replace them; extra hair is most noticeable after washing or brushing; may take many months to return to normal volume; chronic past six months, see your doctor. DermNet: shed hair turns up on comb, brush, basin, pillow; heavy at first, peaks after several months, tapers over 6 to 9 months in most cases; recovery may be incomplete in some. Page advice: compare a wash day with a wash day; a count shows a rough trend, can't tell the cause, can't prove a product worked. |
| `thin-hairline-styling` (verified 2026-11-23 through the Shopify connector) | Hairstyles for thin hair, Haircuts for thin hair, Thinning hair, Fine thin hair over 50 | thinning hairline, hairstyles for thinning hairline, tight hairstyles, receding temples | 1. If it hurts, it's too tight (S01). 2. Style around a thinner hairline: 3 ways (S02). 3. A fringe or loose side part falls forward and covers more hairline (S03). 4. Signs a style is too tight (S04). 5. The frontal band sign, usually in women after menopause (S05). 6. Hat or scarf: pull back loosely, silk or satin covering (S06). 7. Braids: thicker, shorter, 6 to 8 weeks max. 8. Check your hairline monthly if you wear tight styles. | AAD: the hairline is one of the first places hair loss from tight styles shows; in female pattern hair loss, hair near the temples may recede; early signs of traction: short broken hairs around the forehead, patches where hair is pulled tight; warning signs: pain from tightly pulled hair, stinging or crusts, scalp pulled up like a tent, change the style right away; a painful style is too tight; thicker braids and locs, keep them short; braids no longer than 6 to 8 weeks; weaves for short periods, sewn-in over bonding glue; after a tight style, loose braids or natural hair for a few months; a covering that rubs adds to it, especially over hair pulled back tight; silk or satin covering is gentler; brush only enough to style; check monthly; frontal fibrosing alopecia often starts as a thin band of bare skin along the front and sides, often with thinner eyebrows, usually diagnosed in women after menopause, can be permanent; it is never too early to see a dermatologist. DermNet: traction mostly affects the front and sides. Page styling advice: a loose side part or a fringe that falls forward covers more of the hairline than hair pulled straight back, no pinning or tension at the edges; moving your part changes where scalp shows but rarely gets to the cause (AAD); colored sprays, fiber powder, a new cut and color change the look. Never say a style fills in or fixes a hairline. |
| `stress-and-hair-shedding` (verified 2026-11-23 through the Shopify connector) | Thinning hair | hair shedding after stress, stress hair shedding | 1. If stress stays, a shed can last longer (S09). 2. Why it starts 2 to 4 months later (timeline, BAD, DermNet). 3. What to do while it passes (gentle handling, less heat and harsh chemicals, track the same way). | AAD: lots of stress is a common trigger (caring for a sick loved one, divorce, losing a job); excessive shedding stops as the body readjusts; if the stressor stays, shedding can be long lived. BAD: physical or mental stress can cause telogen effluvium; can occur around 3 months after a trigger; most noticeable after washing or brushing; chronic past 6 months, see your doctor; 1 in 3 no cause found; fibre powders or sprays give the appearance of greater thickness; avoid harsh brushing, limit heat tools, avoid bleaching or relaxing; a blood test may rule out thyroid conditions and iron deficiency. DermNet: noticed 2 to 4 months after the trigger; tapers over 6 to 9 months in most cases. Gradual thinning, patches or a receding hairline are a different sign (AAD): do not call a shed 'thinning hair' on this page's pins. |
| `how-fast-does-hair-grow` (verified 2026-11-26 through the Shopify connector) | Haircuts for thin hair, Hairstyles for thin hair | how fast does hair grow, growing out a haircut, hair stuck at one length | 1. How much hair grows in 3, 6 and 12 months (T03). 2. Stuck at one length: ends breaking as fast as it grows (T04). 3. Why scalp hair gets long and eyebrows don't (growth phase). | MedlinePlus: about half an inch a month for healthy hair; most hairs grow for up to six years, then fall out and new hairs grow in. DermNet: about 1 cm a month; scalp anagen up to 6 years or longer; short hairs (lashes, brows) around one month. Cleveland Clinic: on average half an inch to one inch a month, speed depends on the person; shaving doesn't affect how fast hair grows back. Page table is simple arithmetic, not a measurement (half an inch a month: about 1.5 in at 3 months, 3 in at 6, 6 in at 12); trims and broken ends take length away. Hair can keep growing at the root while ends break off; AAD habits (conditioner after washing, gently combing wet hair with a wide-tooth comb, limiting heat) help keep length and don't change growth speed. Never say anything (product or habit) makes hair grow faster. |
| `seasonal-hair-shedding` (verified 2026-11-26 through the Shopify connector) | Thinning hair | seasonal hair shedding, hair shedding in autumn | 1. Two studies: most resting hairs in summer or early autumn (T08). 2. Seasonal shed or something else: 3 checks (T09). | Kunz 2009 (823 women already complaining of hair loss): resting hairs highest in summer, smaller spring peak, lowest late winter. Courtois 1996 (10 men; lead author at a cosmetics lab): end of summer and start of autumn, some about two peaks a year. Resting hairs are the ones that shed next. The page read only the study summaries; neither summary gives a number of weeks for a seasonal shed (say "study summary"). Telogen effluvium timelines are a different thing: AAD, noticed a few months after a stressor; Cleveland Clinic, acute under six months, chronic over six. Checks: look back a few months for a trigger (AAD: illness with a high fever, an operation, giving birth, lots of stress), a repeat at the same time of year fits but doesn't prove it, a short hair may be broken, photos beat memory. Ask a dermatologist if it doesn't ease, passes six months, the part keeps widening, or there are bald patches or scalp changes. |
| `hyaluronic-acid-hair-serum` (verified 2026-12-14 through the Shopify connector) | Hair care ingredients, Dry scalp care | hyaluronic acid hair serum, dry scalp humectant | 1. Binds up to 1,000 times its volume, research is on skin (Y02). 2. Humectants on a dry, tight scalp, mostly paired with occlusives (Y01). 3. Label names: Hyaluronic Acid, Sodium Hyaluronate, Potassium Hyaluronate. 4. Hyaluronic acid vs glycerin. | Cleveland Clinic: a substance the body makes, very good at retaining water, used in moisturizing creams, lotions, ointments and serums; reactions are rare. 2021 review (Molecules): can bind water up to 1000 times its volume; high molecular weight stays on the skin surface as a film, low molecular weight can raise skin moisture; no rigorous evidence fully justifies the link to fewer wrinkles; sodium and potassium salts are cosmetic ingredients. 2016 review (Indian Journal of Dermatology): humectants draw in water, glycerol (glycerin) is the most effective humectant, humectants are a double-edged weapon and can increase water loss, so they are mostly combined with occlusives that seal water in. None of the sources tests hair strands. Aftergrow has no hyaluronic acid; its moisture holders are glycerin (second on the label), lactic acid and gluconolactone. FDA: ingredients listed in descending order. |
| `niacinamide-for-scalp` (verified 2026-12-14 through the Shopify connector) | Hair care ingredients, Head spa at home | niacinamide for scalp, niacinamide oily scalp | 1. The oil studies were on faces (Y03). 2. Label checklist: find it, look for a percentage (5% or less, start low if sensitive), read claims, stop if the scalp reacts. | Niacinamide is a form of vitamin B3, also called nicotinamide (DermNet, Cleveland Clinic). DermNet: can improve the skin barrier by lowering water loss, raising skin hydration. 2006 study (Journal of Cosmetic and Laser Therapy): a 2% niacinamide moisturizer lowered facial oil in two small trials (Japan, 50 vs 50 for 4 weeks, lower oil rate at weeks 2 and 4; USA, 30 people, 6 weeks, surface oil down but not the production rate); authors say "may be effective"; no scalp. Cleveland Clinic: most skin care has 5% or less; start low with sensitive skin; generally gentle, rarely allergic reaction, itching, mild burning or redness. Aftergrow has no niacinamide. Never say it does anything on the scalp. |
| `daily-scalp-routine-habit` (verified 2026-12-14 through the Shopify connector) | Head spa at home, Aftergrow Scalp Serum | scalp care routine, new year hair routine, daily habit | 1. 66 days on average to feel automatic (Y04). 2. Tie it to a cue (Y05). 3. Carry-on liquids rule (Y06). 4. Missed a day: no extra drops. | 2012 review (British Journal of General Practice): repeating a simple action in the same context makes it more automatic; a daily action took 66 days on average to feel automatic, with wide variation; simple actions became automatic faster than more involved routines; missing one day did not seriously set the habit back (say "seriously"); a tick sheet can help. Cues on the page: after brushing teeth at night, after drying hair, after washing your face, when putting on pajamas; keep the bottle where you see it. Don't add extra drops for a missed day. FDA: keep containers clean, tightly closed, away from temperature extremes. Transportation Security Administration: carry-on liquids 3.4 ounces (100 mL) or less per item in one quart-sized bag (spell out the name: the validator rejects "TSA"). Aftergrow is 1 fl oz (30 mL), about 30 days per bottle. Using it every day does not change the timeline of a shed. |
| `hair-growth-cycle` (verified 2026-12-14 through the Shopify connector) | Thinning hair, Fine thin hair over 50 | hair growth cycle, phases of hair growth, anagen catagen telogen | 1. 85% to 90% of follicles growing (Y07). 2. The growth phase gets shorter with age (Y08). 3. Sources give different numbers: treat them as rough. 4. Exogen has no firm duration. | DermNet: anagen 2 to 6 years (85% to 90% of follicles), catagen 2 to 3 weeks (1% to 3%), telogen about 3 months (5% to 10%); hairs aren't all in the same phase at once; telogen hairs rest until new growth forces them out; anagen varies with body site, age, nutrition and hormones, gets shorter with age, stress and poor diet can shorten it (pins say only "stress": "diet" is banned); scalp hair is longer because its anagen is longer; 50 to 100 a day normal (also AAD). Cleveland Clinic: up to four years of anagen, 80% to 90%; in telogen effluvium up to 70% of anagen hair enters telogen early, two to three months after a stressor. No source gives an exogen duration. A short hair may be a broken one (page's own voice, not DermNet). Aftergrow does not change any phase. |
| `scalp-serum-tingle` (verified 2026-12-17 through the Shopify connector) | Dry scalp care, Hair care ingredients | itchy scalp, scalp serum tingle, tea tree oil for scalp, peppermint oil scalp | 1. Itchy scalp after a new product: burning or stinging (Z01). 2. Should a scalp serum tingle? (Z02). 3. Tea tree oil on your scalp: checks (Z03). 4. Read the list for Melaleuca Alternifolia or Mentha Piperita. | None of the sources in the article link a tingle to how well a product works (say "no source here"). Cleveland Clinic: contact dermatitis can burn or sting; an irritant rash may appear in minutes; with signs of contact dermatitis don't use essential oils like tea tree until you contact a provider, because new products can make the rash worse (that is the reason not to add products to a rash, not the reason to stop the one that caused it); see a provider if a rash blisters, hurts, comes back, looks infected, itches all the time or doesn't go within a week. Stopping a product that burns or stings is the article's and Aftergrow's label advice ("Stop use if irritation occurs"). 2016 review (Contact Dermatitis): tea tree oil has caused the most published allergic reactions of all essential oils; fresh oil is a weak to moderate sensitizer; oxidation makes allergy more likely; most reactions come from pure oil, cosmetics a minority; people allergic to it react more often to fragrance mixes and other essential oils. NCCIH: tea tree redness or irritation more likely if old or exposed to heat, light or air; not to be swallowed; peppermint oil on skin can cause rashes and irritation; neither NCCIH page covers scalp or hair. DermNet: avoid neat, undiluted oils on skin; each essential oil can have 100+ components. Aftergrow lists no tea tree or peppermint oil. Spell out NCCIH on images (validator rejects all caps). |
| `homemade-hair-serum` (verified 2026-12-17 through the Shopify connector) | Hair care ingredients, Head spa at home | rice water for hair, apple cider vinegar rinse, aloe vera for hair, homemade hair serum | 1. Rice water: what the starch may do, not proven (Z04). 2. Homemade rinse safety checks (Z05). 3. Vinegar on skin: 16 of 22 mild side effects (Z06). 4. Aloe gel vs latex: a cut leaf gives you both. | Cleveland Clinic (rice water): starch acts like a conditioner on the cuticle and may help keep strands from fraying or breaking, not scientifically proven; reported benefits anecdotal; soak the rice 30 minutes to two hours (that is making the water, not time on hair); a long soak to ferment could add bacteria; on hair after washing, about 20 minutes, then rinse (not rinsing well could irritate); with an inflamed scalp, advises against it. NCCIH: no research on aloe for hair or scalp; gel from inner leaf, latex from outer layer; topical gel generally well tolerated, occasional burning, itching, rash, eczema. Pediatric Dermatology 2019: 22 people, half with atopic dermatitis, forearm soak in 0.5% acetic acid 10 minutes a day for 14 days, 16 reported mild side effects. Int J Trichology 2014: scalp pH about 5.5, hair shaft about 3.67; alkaline pH may increase friction, lower-pH shampoo may mean less frizz (does not test vinegar). FDA: makers (including individuals) are responsible for safety; contamination routes include ingredients, weak preservation, packaging, storage and fingers; wash hands first. Aftergrow has none of the three; preservatives sodium benzoate and potassium sorbate. Avoid "DIY" in copy (validator: all caps). |
| `hair-shedding-after-covid` (verified 2026-12-17 through the Shopify connector) | Thinning hair | hair shedding after covid, shedding after flu or illness | 1. Timeline: starts 2 to 3 months after covid, lasts 3 to 6 months (Z07). 2. 3 signs it may not be a shed (Z08). 3. About 20% in studies. 4. Mild covid can still be followed by shedding. | AAD: shedding after covid usually begins 2 to 3 months after and lasts 3 to 6 months, then eases on its own for most; about 20% of people in studies; pneumonia, scarlet fever and flu can do the same, especially with a high fever; you don't need severe covid; alopecia areata can flare 1 to 3 months after covid with round or oval bald patches; see a board-certified dermatologist if unsure why, or if it seems dramatic or patchy. Abrantes 2021 (30 people): median onset 45 days after a positive test, median duration 47.5 days (12 to 100); Hussain 2022 (19 studies, 465 people): mean onset 74 days. DermNet: 2 to 4 months after a trigger; tapers over 6 to 9 months in most; can stay higher for years for some. Cleveland Clinic: over 6 months is chronic telogen effluvium; telogen effluvium alone shouldn't come with rash, itching, burning, pain or flaking. The 6-month and scalp-symptom advice to see a dermatologist is the article's own (credit Cleveland Clinic only for the facts). On a timeline, label the 3 to 6 months as a duration, not a month mark. |
| `vitamins-in-hair-serums` (verified 2026-12-24 through the Shopify connector) | Hair care ingredients | collagen hair serum, vitamin C serum, retinol, vitamin E | 1. Collagen: fibers too large to get through skin (AB01). 2. Label names (AB02). 3. Face serum on the scalp: 3 checks (AB03). 4. Vitamin C and E together (skin, sun damage). | The sources describe skin only; none covers hair strands or the scalp. Cleveland Clinic: vitamin C (Ascorbic Acid, L-Ascorbic Acid) can result in less cell damage and better-looking skin, sensitive to sun, heat and light (dark packaging), over 20% risks serious irritation, start low with sensitive skin; retinol is a form of vitamin A, exfoliates and increases collagen production, start slow every other day, avoid sunburned, broken or irritated skin, makes skin more sensitive to sunlight, side effects dry, irritated skin, itching or burning, peeling. Linus Pauling Institute: vitamin E a fat-soluble antioxidant, Tocopherol is one form, unstable on its own, some ester forms led to allergic contact dermatitis; C and E together more protection from sun damage than either alone (skin). Harvard Nutrition Source: collagen the most abundant protein in the body; fibers too large to get through the skin's outer layers; research hasn't shown shorter collagen peptides do better; doesn't cover hair products. Face serum on the scalp: sources don't cover it, ask a dermatologist first (page's own advice, not Cleveland Clinic). Aftergrow has tocopherol (ninth, protects the formula), no vitamin C, retinol or collagen. |
| `peptide-hair-treatment-or-scalp-serum` (verified 2026-12-24 through the Shopify connector) | Hair care ingredients, Aftergrow Scalp Serum | peptides for hair, peptides for women (+400%, ingredient education only) | 1. Where each goes (AB04). 2. Find the peptides on a label (AB05). 3. Molecule size: large ones attach outside the strand, small ones can move in. | Never write "treatment" on a pin (brand book): say conditioner, mask or leave-in. A peptide product for the lengths is often a conditioner, mask or leave-in and many rinse out; a peptide scalp serum is made for the scalp and usually stays on until the next wash; the name doesn't tell you, the directions do. Cleveland Clinic: peptides are strings of amino acids; only one part of what makes a product work (skin care). 2015 review (Int J Trichology): polypeptides and proteins are conditioning ingredients that cling to hair; conditioners lower friction, detangle, limit frizz, ease combing; large molecules attach outside, small ones can move in, especially damaged hair; small protein hydrolysates have been known to protect hair against chemical and environmental damage; conditioner on the lengths, off the scalp. Label: "hydrolyzed" before a protein name, or names with peptide. Aftergrow lists five peptides that condition the scalp and support the look of thicker hair. |
| `scalp-serum-thick-hair` (verified 2026-12-24 through the Shopify connector) | Head spa at home, Aftergrow Scalp Serum | scalp serum thick hair, how to apply scalp serum curly hair | 1. Part, clip, drops on the part (AB06). 2. What gets in the way, by hair type (AB07). 3. More hair doesn't mean more serum. | Part into small sections to see the skin; drops on the skin along each part; use the label amount, which stays the same with thick hair. Thick: drops can sit on top, smaller sections; coarse: a part can close quickly, hold it open; curly: comb textured hair damp with a wide-tooth comb (AAD), detangle on wash day; long: lengths fall over the part, clip up loosely. Keep the dropper tip off hair and scalp. AAD: avoid pulling and tugging when combing; wear hair loosely pulled back; dry, textured, curly or thick hair at least once every 2 to 3 weeks; towel or t-shirt, air dry, lowest heat. |
| `judge-hair-product-claims` (verified 2026-12-24 through the Shopify connector) | Aftergrow Scalp Serum, Hair care ingredients | scalp serum reviews, how to spot fake reviews | 1. 4 review checks (AB08). 2. Test words say a test happened, not what it found. 3. Two photos can differ in light, angle, hair state and camera. | Never write "before and after" or "clinically" on a pin (banned / catalog-pin risk). FTC: consider the source; look at the reviewer's other reviews (an account with one review for one product may be fake); a burst of reviews in a short time can mean fake; fake reviews aren't always positive; look for a label or badge; read widely; you can't assume you can spot a fake; Aug 2024 final rule bans fake and AI-generated reviews, paid reviews that must be positive or negative, undisclosed insider reviews, suppressing reviews. FDA: "hypoallergenic" has no federal standard. 2025 paper (J Cosmet Dermatol): inconsistent views and image quality lower the value of photos for tracking change. Spell out Federal Trade Commission on images (validator rejects all caps). The page's Aftergrow section mentions study numbers: no numbers on pins. |
| `what-to-look-for-in-a-scalp-serum` | Aftergrow Scalp Serum | how to choose a scalp serum | 1. Eight checks before you buy a scalp serum. 2. "Hypoallergenic" has no federal definition. 3. Judge a serum fairly: same place, light, part and angle. | "Unscented" may still contain fragrance (FDA). "Hypoallergenic" has no federal standard (FDA). Ingredients at 1% or less can be in any order. Wash as often as your hair gets dirty or oily (AAD). |
| `how-to-use-a-scalp-serum` | Head spa at home | how to use scalp serum, wet or dry hair | 1. Wet or dry hair? Before or after washing? 2. Patch test first: behind the ear, 24 hours. | Follow your serum's label. Aftergrow: a few drops on a clean, dry scalp. Make a part where you can see the skin. Patch test: a few drops behind the ear, wait 24 hours. |

`hair-serum-or-scalp-serum` (C04) and `how-to-read-a-scalp-serum-label` (E05) already have one pin each and take more angles from the Fact sheet.

## Hooks that get saved and shared (George, Oct 23: "holy shit, I didn't know that about hair")

Every run, at least 3 of the new pins come from this bank. Each headline is a true, sourced fact that surprises, and the pin pays it off. That makes people save it and send it to a friend. Never exaggerate, never scare, and never claim beyond the source.

| Hook (headline idea) | Source | Page | Board |
|---|---|---|---|
| 100 brush strokes a day is a myth | AAD | `breakage-or-shedding` | Thinning hair |
| Dry shampoo doesn't clean your hair | AAD | `oily-scalp-dry-hair` | Head spa at home |
| "Hypoallergenic" has no legal definition | FDA | `what-to-look-for-in-a-scalp-serum` | Hair care ingredients |
| Taking biotin? It can throw off your blood tests | FDA | `scalp-serum-or-hair-supplement` | Hair care ingredients |
| "Natural" on a hair label has no rule behind it | FDA | `natural-scalp-serum` | Hair care ingredients |
| Hair color can make thin hair look thicker | Cleveland Clinic | `make-hair-look-thicker` | Fine thin hair over 50 |
| A widening part is a reason to see a dermatologist, not to switch shampoo | AAD | `make-hair-look-thicker` | Thinning hair |
| Your ponytail could be thinning your hair (tight styles pull on fragile hair) | AAD | `make-hair-look-thicker` | Hairstyles for thin hair |
| A shorter cut or layers can make thin hair look fuller | Cleveland Clinic | `make-hair-look-thicker` | Haircuts for thin hair |
| Scratching an itchy scalp can loosen hair | AAD | `can-dry-scalp-cause-hair-loss` | Dry scalp care |
| Blow-drying can dry your scalp even more (retired 2026-11-30: on the page it is a scalp psoriasis tip) | AAD | `can-dry-scalp-cause-hair-loss` | Dry scalp care |
| For 1 in 3 people with telogen effluvium, no cause is found | BAD | `hair-shedding-vs-hair-loss` | Thinning hair |
| Conditioner on your scalp can make it greasy | Cleveland Clinic | `oily-scalp-dry-hair` | Head spa at home |
| Ingredients under 1% can be listed in any order | FDA | `how-to-read-a-scalp-serum-label` | Hair care ingredients |
| A hair growth claim makes a cosmetic a drug, legally | FDA | `make-hair-look-thicker` | Hair care ingredients |
| Fragrance-free isn't irritation-free | FDA | `fragrance-free-hair-routine` | Hair care ingredients |
| Wet hair breaks more easily: let it dry a bit before you comb | AAD | Fact sheet | Thinning hair |

**Formats that carry a hook:**
- myth vs fact (`contrast` or `split`)
- crossed-out habit and its swap (`swap`)
- one big number (`bignum`)
- label callouts (`label`)

**Titles.** Put the board's search phrase, or the hook containing it, in the first 40 characters. Check phrases against `research/`. Examples:
- "Thinning hair or normal shedding? Losing 100 hairs a day is normal"
- "Fine thin hair over 40 or 50? Stop these 5 habits"

## Promotion (Pinterest ads) readiness

Pinterest ads ban weight-loss content, and ad review checks the landing page. `/pages/how-it-works` says "such as fast weight loss", so pins linking there are not for promotion until George changes that line. Every other live page is fine to promote. Flag it in line 4 when a winner links to how-it-works.

## Make

- **New designs** go in a new file `engine/batchN.py` (N = 3, 4, ...). Copy the header and the `__main__` block of `engine/batch2.py`, and `import batch2` so all 25 layouts are available.
- **The file defines** `PINS` (designs, same format as `batch2.PINS`) and `COPY`, a list of rows `(id, slug, board, title, description, link, alt)`. Import `L` and the board and page constants from `queue_build`.
- **Render** with `python3 -I engine/batchN.py pins <IDs>`, then run `python3 -I engine/queue_build.py .`. It finds the new batch, validates it and orders the ready queue.
- **Start from a working pin.** Each layout has its own fields, so copy the dict of a pin that already uses that layout and change the text. Never invent field names.

| Layout in `pinengine.py` | Copy from | Layout in `batch2.py` | Copy from |
|---|---|---|---|
| timeline | A01 | bignum | A02 |
| ledger | E02 | definition | A05 |
| viewfinder | G02 | list2 | A06, A07, D01, D06, F05 |
| checklist | A03, A10 | ruler | A08 |
| contrast | E06 | curve | B01 |
| swap | D04 | split | B02, C04 |
| cycle | A04 | frames | B07 |
| list | B04 | parts | C03 |
| steps | C01 | grid4 | C07, E04 |
| strand | F01 | schedule | D05 |
| | | ledger2 | E01, E03, H02 |
| | | label | E05 |
| | | grid6 | E07 |
| | | weekline | G03 |
| | | protocol | H03 |

- **Fields** are `butter`, `espresso`, `white` and `porcelain`. Use `<br>` for deliberate line breaks and `&nbsp;` to keep "6&nbsp;months" together.

## Quality gate (every new pin, before it is pushed)

- **Look at it twice.** View the render at full size and at 236 px wide; the headline must read at feed size. Every word on the image matches the copy. No line ends with a single stranded word.
- **Run `queue_build.py`.** It must print `problems: none`. It checks:
  - title, description and alt text lengths
  - banned words in the copy and on the image
  - drug names, exclamation marks and all-caps words
  - "hair loss" outside descriptions
  - UTM tags, boards and image files
  - links to unverified pages, and more than 8 pins on one page
- **Banned anywhere:**
  - weight loss, diet, slim, before and after, regrow
  - stop or prevent hair loss, cure, treat (and treatment)
  - clinically proven, miracle, holy grail, detox, game-changer
  - any drug name or drug class, GLP-1
  - em dashes, exclamation marks, emoji, all caps
  - "Hair loss" may appear in descriptions only.
- **Claims and proof.** Cosmetic claims only, and only facts from the **Fact sheet** below. No review counts, ratings, customer numbers, before and after, or AI people as customers.
- **Title:** under 100 characters, with the keyword in the first 40.
- **Description:** 150 to 280 characters, with the keyword in the first sentence and a soft call to action.
- **Alt text:** describes the image.
- **Links.** Only pages in `LIVE_PAGES` in `engine/queue_build.py`. To add a page, read it with WebFetch (the shell can't reach getaftergrow.com). Confirm it loads with real content that answers the pin, then add it to `LIVE_PAGES` with the date.

## Fact sheet (checked Oct 11, 2026; pins may state only these, plus the facts in the Journal page map)

- **American Academy of Dermatology**, "Do you have hair loss or hair shedding?":
  - "It's normal to shed between 50 and 100 hairs a day."
  - Excessive shedding is noticed "a few months after the stressful event."
  - "Within six to nine months, the hair tends to regain its normal fullness."
  - The medical term is telogen effluvium.
  - Triggers include giving birth, high fever, an operation, recovering from an illness, lots of stress and stopping birth-control pills. AAD also lists losing 20 pounds or more; pins never say that.
- **American Academy of Dermatology**, "Hair loss in new moms" (page title "Hair loss in new moms: Dermatologist tips"; on slides call it "Dermatologist tips for new moms"):
  - "Hair shedding usually peaks about four months after giving birth."
  - "Most women see their hair return to its normal fullness by their child's first birthday."
  - "If your hair does not regain its normal fullness after one year, you may want to see a dermatologist." (checked Oct 11, 2026)
  - Tips: "Use shampoo and conditioner that add volume." Use conditioner mainly on the ends. "Try a new hairstyle." "Some haircuts make hair look fuller." (checked Oct 11, 2026)
- **American Academy of Dermatology**, "10 hair care habits that can damage your hair" (checked Oct 11, 2026; habit, then the fix):
  - Rubbing shampoo into the length: "Gently massage shampoo into your scalp."
  - Skipping conditioner: "Use conditioner after every shampoo."
  - Rubbing hair dry with a towel: "Wrap your hair in a towel to absorb the water." "Let your hair air dry."
  - Brushing wet hair: straight hair, "Let your hair dry a bit before you gently comb it with a wide-tooth comb"; textured hair or tight curls, comb while damp with a wide-tooth comb.
  - Hot tools: "Use the lowest heat setting." "Use these tools less frequently, aiming for once a week, or even less often."
  - Long-hold styling products: "Try a hairstyle that does not require this product."
  - Pulling hair back tightly (ponytail, bun, cornrows): "Wear hair loosely pulled back." "Use covered rubber bands made especially for styling hair."
  - Color, perms, relaxers: stretch the time between touch-ups (every 8 to 10 weeks or longer in winter); "Have only one service"; if more than one, perm or relax 2 weeks before color.
  - "Hair never needs 100 brush strokes a day. That's a myth." "Brush and comb your hair only to style it." Use a wide-tooth comb, gently.
- **/pages/how-it-works:**
  - "Each hair on your head grows for years, then rests for about three months before it falls out." (checked Oct 11, 2026)
  - "New hairs grow from the same follicles, but they take months to reach length."
  - "A shock to the body sends many hairs into the resting phase at once."
  - Hair often sheds "two to four months after a big change in the body."
  - For most people it "settles on its own within six to nine months."
  - Each hair "rests for about three months before it falls out."
  - "If shedding is still heavy after six months, see a dermatologist."
- **/pages/ingredients:**
  - Five peptides that condition the scalp and support the look of thicker hair. Results vary.
  - Six plant extracts: eucalyptus (a fresh, clean scalp feel), soybean germ, wheat germ, scutellaria root, rosemary (a fresh feel) and saw palmetto.
  - Water-based.
  - Free from: added fragrance, parabens, sulfates, silicones, phthalates and mineral oil. Fragrance-free means no ingredient is added just for scent; it doesn't mean allergen-free.
  - Contains soy and wheat.
- **/products/scalp-serum:**
  - "For fuller-looking hair."
  - Directions: "Apply a few drops to a clean, dry scalp. Massage for 1 to 2 minutes. Do not rinse. Use once a day."
  - The 90-Day Protocol: $108 for 3 bottles every 3 months, free shipping, skip or cancel anytime, refund on the first order.
- **/pages/the-check-in:**
  - A part photo at week 0 (when the bottles arrive), week 6 and week 12, then choose: keep going, take a break, or use the guarantee. Aftergrow sends reminders.
  - Photo rules: same window, daylight, same time of day; phone above the head, camera down, about a foot away; no filter, flash or zoom; dry hair parted in the same place.
- **/blogs/journal/how-to-read-a-scalp-serum-label:**
  - Ingredients run from most to least, and those at 1% or less can be in any order.
  - "Fragrance" or "Parfum" means added fragrance, and "unscented" products may still contain fragrance.
  - Aftergrow's list starts with water.
- **/blogs/journal/hair-serum-or-scalp-serum:**
  - "The difference is where it goes": a hair serum for the lengths and ends, a scalp serum for the skin of the scalp.
  - Use the scalp serum first, then the hair serum on the lengths.

## Boards and the evidence behind them

### Pinterest's own search data (Oct 23, 2026)

Since Oct 23 we have real numbers: Pinterest Trends, for US women aged 35 to 64, pulled through Composio. They're saved in `research/pinterest-trends-2026-10-23.csv`, and `research/README.md` explains them. They overturn most of the Oct 11 board evidence below.

- **Where the demand is.** By far the biggest demand is **haircuts and hairstyles for thin, fine or thinning hair**. "Hairstyles for thin hair" and "thin hair haircuts" lead the cross-cluster benchmark. The "thinning hair" phrases skew to our buyer: 59 to 72% of their searchers are 35 to 64. "Haircuts for thinning hair" is up 100% year over year.
- **"Fine thin hair over 50"** is up 2,500% year over year, with 51% of searchers aged 45 to 64. "Hair over 50" draws 83% of its searchers from ages 35 to 64.
- **Dry and itchy scalp** draws 58% of its searchers from ages 35 to 64 and peaks January to February. **Head spa** and **scalp massage** are growing.
- **No measurable demand:** hair shedding, telogen effluvium, scalp serum, peptides for hair, menopause hair. "Hair loss" is suppressed (no data at all).
- **Postpartum hair** searchers are 67 to 70% aged 25 to 34, outside our buyer. GLP-1 searches on Pinterest are meals and recipes, not hair.

### The boards since Oct 23, 2026 (restructured with George's yes)

| Board | Tailwind board ID | Was | Why |
|---|---|---|---|
| Hairstyles for thin hair | 1108448595728308247 | Hair progress photos | The biggest search in our space; peaks in November |
| Haircuts for thin hair | 1108448595728308242 | Postpartum hair care | Second biggest; "haircuts for thinning hair" +100%, up to 72% of searchers aged 35 to 64 |
| Fine thin hair over 50 | 1108448595728308244 | Hair care tips for women over 40 | +2,500% year over year; 51% of searchers aged 45 to 64 |
| Thinning hair | 1108448595728308241 | Hair shedding explained | "Thinning hair" has demand and skews older; "hair shedding" shows none |
| Dry scalp care | 1108448595728308246 | Healthy hair habits | 58% of searchers aged 35 to 64; peaks January to February |
| Head spa at home | 1108448595728308243 | Scalp care routine | "Head spa" and "scalp massage" +20% |
| Hair care ingredients | 1108448595728308245 | (same) | Rosemary water +400%, peptides +400% for women |
| Aftergrow Scalp Serum | 1108448595728308248 | (same) | Brand and product |

- The four postpartum pins (B01, B02, B04, B07) stay on `HOLD`. Their old board is now "Haircuts for thin hair", so postpartum would need a new board first, and that's George's call.
- F01 and G02 moved to Thinning hair, F05 to Hairstyles for thin hair, and G03 to Aftergrow Scalp Serum.
- **Demand gap.** The three biggest boards (haircuts, hairstyles, fine thin hair over 50) have one landing page between them, `make-hair-look-thicker`, which is capped at 8 pins.
  - Three articles were drafted on Oct 23, 2026 and sent to George's site chat for publishing (prompt in the Project at `claude/journal/pinterest-landing-articles-prompt.md`): `best-haircuts-for-thin-hair`, `hairstyles-for-thinning-hair` and `fine-thin-hair-over-50`.
  - **Every run, check Shopify for those three handles** (`graphql_query`: `articles(first: 3, query: "handle:best-haircuts-for-thin-hair OR handle:hairstyles-for-thinning-hair OR handle:fine-thin-hair-over-50") { nodes { handle publishedAt body } }`).
  - When one is published, verify it the usual way, add it to `LIVE_PAGES` and to the page map with the sourced facts on the page, then make its pins first, up to 8 per page:
    - `best-haircuts-for-thin-hair` feeds Haircuts for thin hair.
    - `hairstyles-for-thinning-hair` feeds Hairstyles for thin hair, including toppers, fibers and wigs, for the "hair toppers for thinning hair" searches.
    - `fine-thin-hair-over-50` feeds Fine thin hair over 50.
  - Until all three are live, line 4 reminds George once a week (Mondays only).

### Evidence as of Oct 11, 2026 (kept for the record)

Tailwind returns a search volume of 0 for all 32 of our saved keywords, so no tool here gives real volume numbers. The evidence below combines four sources:
- Pinterest's own trend report
- Pinterest topic pages, which exist only for searched topics
- Tailwind's keyword data, which scores buying intent for terms it recognizes
- what ranks today

| Board | Main searches | Evidence |
|---|---|---|
| Hair shedding explained | hair shedding, how much hair shedding is normal, telogen effluvium, hair shedding timeline | Pinterest topic pages exist for "hair shedding" and "hair shedding remedies". Tailwind recognizes "hair shedding". The top results today are small blogs, which is winnable. AAD covers the facts. |
| Postpartum hair care | postpartum hair shedding, postpartum hair care, postpartum hair loss (descriptions only) | There's a Pinterest topic page for "hairstyles for postpartum hair". "Postpartum hair care" scores 0.57 buying intent in Tailwind, among our highest. AAD has a dedicated page. |
| Scalp care routine | scalp care routine, how to apply scalp serum, scalp care vs hair care | Pinterest's Skinvested trend shows "scalp treatment aesthetic" +38% and "scalp scrub recipe" +31%. Tailwind recognizes "scalp care routine". |
| Hair care tips for women over 40 | hair care tips for women over 40 and 50, aging hair care, fine hair tips | There's a Pinterest topic page for "aging hair care". Renamed from "Hair care over 40", which Tailwind didn't recognize, to lead with the head phrase "hair care tips". |
| Hair care ingredients | rosemary for hair, peptides for hair, how to read ingredient labels, fragrance-free | Ingredient searches are the fastest-growing hair-care terms in Pinterest's 2026 report (rosemary water +269%). "Rosemary for hair" scores 0.62 in Tailwind, our second highest. |
| Healthy hair habits | healthy hair tips, how to brush shedding hair, heat styling for fine hair | Tailwind recognizes "healthy hair habits". Top-ranking pins in the niche tag #HealthyHairTips. |
| Hair progress photos | hair progress photos, 90 day hair routine | Renamed from the branded "The Aftergrow Check-in", which nobody searches. This has the weakest evidence of the 8. Judge it on our own data after 60 live days. |
| Aftergrow Scalp Serum | scalp serum, peptide scalp serum, fragrance-free scalp serum | "Scalp serum" has our highest buying-intent score in Tailwind (0.63). |

**Keyword bank for explore pins:** why is my hair shedding, hair shedding after stress, hair shedding 3 months later, how long does postpartum shedding last, scalp massage, wash day scalp care, fine hair tips, fragrance free hair care, peptides for hair, eucalyptus for scalp, rosemary water for hair (after the Journal article exists), hair care tips for women over 50.

## Backlog: ideas held until a page answers them

**Unlocked by Journal articles that already exist** (build them from the page map):
- A09 (shedding myths): `hair-shedding-vs-hair-loss`
- D03 and D07 (fuller-looking styling): `make-hair-look-thicker`
- F02 (wash-day habits): `oily-scalp-dry-hair`
- F04 (questions for a clinician): `scalp-serum-or-hair-supplement`
- The first rosemary pins: `scalp-serum-or-scalp-oil`

**Still held:**

| Ideas | The page they need |
|---|---|
| Postpartum cluster: B03, B05, B06 | A postpartum Journal article covering timing, baby hairs and a gentle routine, with "Pregnant or nursing? Ask your clinician first." The postpartum board has no page of its own yet. This is the most valuable page to write next. |
| Rosemary, full cluster | A dedicated Journal article on rosemary for hair: what it is, how it's used, its honest limits. Highest trend value (+269%). |
| C02 | A Journal article on scalp massage |
| D02 | A Journal article on how hair changes in your 40s and 50s |
| C06, F03 | Short answers on the FAQ page (morning or night, silk pillowcases) |
| G01 | A printable 90-day tracker PDF on the Month-Three Guide page |
| H01, C08 | A real product photo (never an invented label) |
| C05 | George's call on the word "detox" (banned in the brand book, rising on Pinterest) |

## Catalog pins (the Pinterest app for Shopify)

The Pinterest app for Shopify publishes product pins on its own, from the product's images, to the board "Products". On Oct 22, 2026 it published 6, one per image on the product page. Four of them break this file's quality gate:
- a "Month 0 / Month 3" hairline before-and-after
- "Clinically Tested" with 90/87/82% figures from a 31-person self-assessment
- "Fuller, thicker, denser-looking hair in as little as 6 weeks"
- a review quoting a "receding hairline", "hair coming back in thicker" and "holy grail"

These are the same claims flagged on Oct 11 as the likely cause of the spam block. **On Oct 23, 2026, with George's yes:**
- The 4 pins were deleted.
- The 4 images were detached from all three Shopify products. They're still in Shopify Files and can be re-attached.

Each run, check board "Products" with `list_board_pins` (board 1108448595728304895). If the app publishes a pin with a before-and-after, a percentage result, a timed result or a growth or regrowth claim, put it in line 4. Never delete catalog pins without George's yes.

## Never

- Never link a pin to a page about weight loss or weight-loss surgery (for example `/blogs/journal/hair-shedding-timeline-and-care`), even if the page is otherwise live. Pinterest bans weight-loss content in ads and treats it strictly in organic.
- Never route around a Pinterest block: no other domains, redirects or link shorteners, and don't post the link through other apps.
- Never schedule more than one canary at a time, and never outside `AP next-canary`.
- Never save one image to many boards on the same day.
- Never delete a published pin.
- Never invent proof, people or results.
- Never change the brand rules, the board names or George's site. Ask him in the report.

## The five-line report

1. **Mode and schedule:** live or blocked, and what was scheduled (how many, which dates). In blocked mode, say whether a canary is queued and when.
2. **What's working:** the top 3 pins by saves and by outbound clicks, with rates. Or "no readable pins yet".
3. **What was made:** new pins and variants, and why.
4. **Needs George:** appeal action, a page to build, a brand-word call. Or "nothing".
5. **Credits:** credits left (`get_account_usage`) and the next reset date. Also the plan (`list_subscriptions`): if it shows a pending cancellation, give the end date, and line 4 says "Tailwind is cancelled and ends <date>. Reactivate it or the autopilot stops scheduling."
