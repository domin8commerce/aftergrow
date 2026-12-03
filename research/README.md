# Pinterest keyword evidence

`pinterest-trends-2026-10-23.csv` is Pinterest's own search data, pulled from the Pinterest Trends API (through the Composio Pinterest connection, tool `PINTEREST_GET_KEYWORD_TRENDS`) on Oct 23, 2026.

## How it was pulled
- Market `US`, `trend_type: monthly` (ranked by last month's search volume), `limit` up to 50.
- Audience filter: `genders: [female]`, `ages: [35-44, 45-49, 50-54, 55-64]`.
- `normalize_against_group: true`, so the numbers inside ONE query share a scale (100 = the highest week of any keyword in that query). Numbers from different queries are not comparable.
- `include_demographics: true`, which gives the age split of everyone searching each keyword.

## How to read the columns
- `last4wk_rel` and `avg52wk_rel`: relative search volume, last 4 weeks and last 52 weeks.
- `yoy_pct`: growth versus a year ago, as Pinterest reports it.
- `share_35_64` and `share_45_64`: share of the keyword's searchers in those ages. This is the fit with Aftergrow's buyer.
- `peak_month`: the month with the highest average volume over the last year (publish 45 to 60 days before it).
- `query`: which pull it came from. **B0 is the cross-cluster benchmark**: one query holding every candidate cluster, so its rows can be ranked against each other.

## What it says (Oct 23, 2026)
1. For US women 35 to 64, Pinterest demand in this space is overwhelmingly **haircuts and hairstyles for thin, fine or thinning hair**. The two biggest phrases, "hairstyles for thin hair" and "thin hair haircuts", are 2 to 10 times anything else in the benchmark.
2. **"Fine thin hair over 50"** is up 2,500% year over year, with 51% of its searchers aged 45 to 64.
3. The "thinning hair" phrases skew older than the "thin hair" ones (59 to 72% of searchers aged 35 to 64).
4. **Dry and itchy scalp** searches skew 35 to 64 (58%) and peak in January and February.
5. **Head spa** and **scalp massage** are growing (+20%), and **rosemary water for hair** is up 400%.
6. **Little or no measurable demand:** hair shedding, telogen effluvium, scalp serum, peptides for hair, menopause hair. **"Hair loss" is suppressed:** the API returns nothing for it.
7. **Postpartum** searches are about haircuts and hairstyles, and 67 to 70% of searchers are 25 to 34, outside Aftergrow's buyer.
8. **GLP-1** searches on Pinterest are about meals and recipes. No hair terms appear.

## Re-run it
The monthly trend layer in RUNBOOK.md re-runs the same calls and saves `pinterest-trends-YYYY-MM-DD.csv` here, so changes can be compared month to month.

## Nov 2, 2026 pull (`pinterest-trends-2026-11-02.csv`)
Same audience filter (US, female, 35-44 to 55-64, normalized, demographics on), one query each for `monthly` (N1) and `growing` (N2), with `include_keywords`: thin hair, thinning hair, fine hair, hair over 50, dry scalp, itchy scalp, head spa, scalp massage, rosemary, scalp, hair routine, hair color. Shares here are computed from the age distribution (35-44, 45-49, 50-54, 55-64), so they are not directly comparable with the Oct 23 file. Hair color terms crowded out the scalp clusters in a 50-row cap; next month, run the scalp cluster as its own query.
- "fine thin hair over 50" +3,000% year over year (56% of searchers 35 to 64).
- New cut phrases rising with our buyer: "shag haircut for thin hair" +1,500% (53%), "mid length haircut for thin hair" +40% YoY and +60% MoM (69%), "medium length haircut for thin fine hair" +50% (68%, growing list), "updos for fine thin hair" +80% (64%), "haircuts for thin fine hair short over 50" +100% MoM.
- We can't name a cut on a pin until a page states it, so this is more weight behind `best-haircuts-for-thin-hair`.
- "Hairstyles for thin hair" is still the biggest thin-hair phrase and peaks in November.
- "Gray hair color ideas" skews old (67% aged 35 to 64), and winter hair color is up 90 to 100% month over month. Our color-treated-hair-care page can serve gentle-color angles, but we can't make shade or style claims.

## Dec 3, 2026 pull (`pinterest-trends-2026-12-03.csv`)
Same audience filter. Four queries: D1 hair `monthly` and D2 hair `growing` (include_keywords: thin hair, thinning hair, fine hair, hair over 50, hair routine), D3 scalp `monthly` and D4 scalp `growing` (dry scalp, itchy scalp, head spa, scalp massage, rosemary, scalp). D4 returned no rows; D2 returned one. Off-topic rosemary rows (recipes, paint colors, a fictional character) and scalp-braid variants were dropped from the file. Shares are computed from the age distribution, as in November.
- Rising cut phrases with our buyer: "best haircut for thin fine hair" +3,500% YoY and +40% MoM (56% aged 35 to 64), "short bob thin fine hair" +300% (66%), "layered bob thin hair" +200% (61%), "pixie cuts for thin hair" +700%. Still no page that names a cut.
- "Updos for fine thin hair" +200% (62%), "thin hair fringe" +70% YoY, +30% MoM (61%, peak November).
- "Hairstyles for thin hair" is past its peak (-20% MoM); "hairstyles for thin hair fine over 50" +100% MoM.
- Scalp: "itchy scalp" +100% YoY (56%), "head spa" +50%, "rosemary water for hair" +300% (43%), "dry scalp treatment diy" 58% aged 35 to 64, all peaking January to February.
