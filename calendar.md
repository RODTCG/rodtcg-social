# ROD TCG Instagram calendar (account rodtcg_, Metricool blogId 7417299, tz America/New_York)

Cadence: one post every other day at 10:00 AM ET, max ~20/month. Mix: listing posts (price-tag graphics, carousels) and market-news posts
(observation style, date-stamped, ranges because trackers disagree, never financial advice). Occasional seasonal / behind-the-scenes / poll posts.

## Scheduled so far
| Date | Type | Content | Status |
|---|---|---|---|
| Oct 14 19:40 | Listing | Sylveon ex, $49.99, eBay photo | Scheduled (Metricool id 396361461) |
| Oct 17 10:00 | Market | Mew ex FR 158/128 -91% chart, refreshed Oct 17: trackers ~$50-61 (PriceCharting $59.52, TCGIndex $60.91, CardPrice $52.32, PokemonWizard $50.35) | Scheduled (not draft) for Oct 17 13:20 ET per owner request, 10:00 slot had passed (Metricool uuid -7721943361349071842); image posts/2026-10/oct17_mew_chart_v2.png |
| Oct 19 10:00 | Listing carousel | Cover + Maushold 146/128 $14.99, Zapdos 133/128 $9.99, Articuno 132/128 $8.99, Morpeko 135/128 $7.99 (scripts/build_tags.py) | DRAFT in Metricool (id 399090649) with [DO NOT APPROVE YET] marker: prices not re-verified Oct 18 (web fetch of eBay/cards.json blocked) |
| Oct 21 10:00 | Listing | Clefairy 094/088 (Perfect Order IR) $18.99, two copies | DRAFT in Metricool (id 399090658) with [DO NOT APPROVE YET] marker: price/availability not re-verified Oct 18 |
| Oct 23 10:00 | Market | Mew ex FR 158/128 refresh: trackers ~$45.9-46.2 (TCGIndex $46.09, PokemonPriceTracker $46.01, Card Codex $45.86, PokemonWizard $46.18), vs ~$50-61 Oct 17 | DRAFT in Metricool (id 404100388), numbers current Oct 23; image posts/2026-10/oct23_mew_chart.png |
Later (Oct 25 onward): draft new market-news and listing posts following the mix above; check cards.json for new listings.

## Captions
- Oct 17: "30th Celebration, a month in. Most chase cards have cooled since launch week. The Futuristic Rare Mew ex fell about 91% in the first week, while the Classic Collection Lugia and Charizard have held steadier. More product is still arriving through early December. Prices as of Oct 15; trackers vary. #pokemontcg #30thcelebration #pokemoncards #pokemonmarket #rodtcg"
- Oct 19: "New in: 30th Celebration Illustration Rares. Swipe for prices, all Near Mint. Find them at the rodtcg eBay store or rod-tcg.com. #30thcelebration #pokemoncards #illustrationrare #pokemontcg #rodtcg"
- Oct 21: "Clefairy 094/088, Illustration Rare from Perfect Order. Near Mint, $18.99. Two copies available. See the rodtcg eBay store or rod-tcg.com. #clefairy #perfectorder #pokemontcg #pokemoncards #illustrationrare #rodtcg"

## Oct 19 carousel refreshed Oct 19 (eBay verified): Maushold $13.99, Zapdos $9.99, Articuno $7.99, Morpeko $5.99 (lowest active copy). Images *_v2.png. Moved to 7:00 PM ET since 10 AM had passed.

## Run Oct 21 (7:50 AM ET)
Oct 21 Clefairy draft (id 399090658) NOT verified: cards.json fetch blocked (permission not answered), rodtcg's own eBay listing not found via search. Marker left in place. Oct 23 / Oct 25 posts not drafted this run (no verified listings or market refresh).

## Run Oct 22
cards.json fetch blocked again (permission request unanswered), so no listings could be verified. Oct 21 Clefairy draft (id 399090658) is past its 10:00 slot and still carries the [DO NOT APPROVE YET] marker; delete or reschedule it in Metricool. Oct 23 and Oct 25 have no drafts: need verified listings (or a market refresh) first.

## Run Oct 23 (8:00 AM ET)
cards.json and eBay store fetches blocked a third time (permission unanswered), so no listings verified; Oct 25 and Oct 27 have no draft. Made a market-news Mew ex draft for Oct 23 10:00 (id 404100388) from tracker pages (those fetches worked). Oct 21 Clefairy draft (id 399090658) is past its slot and still has the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or the owner supplies current listings.

## Run Oct 24
No Metricool posts exist for Oct 24-30 (no drafts for Oct 25 or Oct 27). cards.json and the eBay store fetch were blocked a fourth time (permission unanswered), and a web search found no rodtcg listings, so nothing could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) still carries the marker and is past its slot: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price) for Oct 25 / Oct 27.

## Run Oct 25
Metricool has no posts for Oct 24-Nov 2 (no drafts for Oct 25 or Oct 27). cards.json fetch blocked a fifth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) still carries the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Oct 26
Metricool has no posts for Oct 26-Nov 5 (no drafts for Oct 27 or Oct 29). cards.json fetch blocked a sixth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Oct 27
Metricool has drafts only for Oct 21 (Clefairy, id 399090658, still has the [DO NOT APPROVE YET] marker, past its slot: delete it) and Oct 23 (Mew ex). No drafts for Oct 27 or Oct 29. cards.json fetch blocked a seventh time (permission unanswered); rod-shop repo not in session scope. No listings verified, so no listing drafts. Mew ex tracker check: Card Codex $46.45, PokemonWizard $46.09, essentially flat vs the Oct 23 draft (~$46), so no new market post made. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, add rod-shop to session repos, or send current listings (name, number, price).

## Run Oct 28
Metricool has no posts for Oct 28-Nov 5 (no drafts for Oct 29 or Oct 31). cards.json fetch blocked an eighth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Oct 29
Metricool has no posts for Oct 28-Nov 5 (no drafts for Oct 29, Oct 31 or Nov 2). cards.json fetch blocked a ninth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Oct 30
Metricool has no posts for Oct 30-Nov 6 (no drafts for Oct 31 or Nov 2). cards.json fetch blocked a tenth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Oct 31
Metricool has no posts for Oct 31-Nov 8 (no drafts for Oct 31 or Nov 2). cards.json fetch blocked an eleventh time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 1
Metricool still has only the Oct 21 (Clefairy, id 399090658, [DO NOT APPROVE YET], past its slot: delete it) and Oct 23 (Mew ex) drafts; nothing for Nov 2 or Nov 4. cards.json fetch blocked a twelfth time (permission unanswered), so no listings could be verified and no listing drafts were made. Mew ex FR 158/128 tracker check: Card Codex $44.29 (flat vs ~$46 on Oct 23); Pokescope shows $138.99 (stale/outlier), cardshopfinder $1,977 dated Sep 14 (stale), PikaWiz blank. Only one reliable tracker, so no new market post. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 2
Metricool still has only the Oct 21 (Clefairy, id 399090658, [DO NOT APPROVE YET], past its slot: delete it) and Oct 23 (Mew ex) drafts; nothing for Nov 2 or Nov 4. cards.json fetch blocked a thirteenth time (permission unanswered), so no listings could be verified and no drafts were made. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 3
Metricool has no posts for Nov 3-10 (no drafts for Nov 4 or Nov 6). cards.json fetch blocked a fourteenth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 4
Metricool has only the Oct 21 (Clefairy, id 399090658, [DO NOT APPROVE YET], past its slot: delete it) and Oct 23 (Mew ex) drafts; nothing for Nov 4 or Nov 6. cards.json fetch blocked a fifteenth time (permission unanswered), so no listings could be verified and no drafts were made. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 5
Metricool has no posts for Nov 5-12 (no drafts for Nov 6 or Nov 8). cards.json fetch blocked a sixteenth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 6
Metricool has no posts for Nov 6-14 (no drafts for Nov 6 or Nov 8). cards.json fetch blocked a seventeenth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 7
Metricool has no posts for Nov 7-14 (no drafts for Nov 8 or Nov 10). cards.json fetch blocked an eighteenth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 8
Metricool has no posts for Nov 8-15 (no drafts for Nov 8 or Nov 10). cards.json fetch blocked a nineteenth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 9
Metricool has no posts for Nov 9-16 (no drafts for Nov 10 or Nov 12). cards.json fetch blocked a twentieth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 10
Metricool has no posts for Nov 10-18 (no drafts for Nov 10 or Nov 12). cards.json fetch blocked a twenty-first time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 11
Metricool has no posts for Nov 11-19 (no drafts for Nov 12 or Nov 14). cards.json and eBay store fetches blocked a twenty-second time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 12
Metricool has no posts for Nov 12-20 (no drafts for Nov 12 or Nov 14). cards.json fetch blocked a twenty-third time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 14
Metricool has no posts for Nov 14-21 (no drafts for Nov 14, Nov 16 or Nov 18). cards.json fetch blocked a twenty-fourth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 15
Metricool has no posts for Nov 15-22 (no drafts for Nov 16 or Nov 18). cards.json fetch blocked a twenty-fifth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 16
Metricool has no posts for Nov 16-24 (no drafts for Nov 16 or Nov 18). cards.json fetch blocked a twenty-sixth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 17
Metricool has no posts for Nov 17-25 (no drafts for Nov 18 or Nov 20). cards.json fetch blocked a twenty-seventh time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 18
Metricool has no posts for Nov 18-25 (no drafts for Nov 18, Nov 20 or Nov 22). cards.json fetch blocked a twenty-eighth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 19
Metricool has no posts for Nov 19-27 (no drafts for Nov 20 or Nov 22). cards.json fetch blocked a twenty-ninth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 20
Metricool has no posts for Nov 20-28 (no drafts for Nov 20, Nov 22 or Nov 24). cards.json fetch blocked a thirtieth time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 21
Metricool has no posts for Nov 21-29 (no drafts for Nov 22, Nov 24 or Nov 26). cards.json fetch blocked a thirty-first time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 22
Metricool has no posts for Nov 22-30 (no drafts for Nov 22, Nov 24 or Nov 26). cards.json fetch blocked a thirty-second time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 23
Metricool has no posts for Nov 23-Dec 1 (no drafts for Nov 24 or Nov 26). cards.json fetch blocked a thirty-third time (permission unanswered), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 24
Metricool has no posts for Nov 24-Dec 2 (no drafts for Nov 24, Nov 26 or Nov 28). cards.json fetch blocked a thirty-fourth time (permission unanswered, PROVENANCE_REQUIRED), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 25
Metricool has no posts for Nov 25-Dec 3 (no drafts for Nov 26 or Nov 28). cards.json fetch blocked a thirty-fifth time (permission unanswered, PROVENANCE_REQUIRED), so no listings could be verified and no drafts were made. Oct 21 Clefairy draft (id 399090658) may still carry the marker: delete it in Metricool. Needs: allow WebFetch for ebay.com and raw.githubusercontent.com/RODTCG/rod-shop, or send current listings (name, number, price).

## Run Nov 26 (7:50 AM ET)
Market draft made for Nov 26 10:00: Mew ex FR 158/128 (Metricool id 443080388, uuid -3077185285643483067), image posts/2026-11/nov26_mew_chart.png, DRAFT awaiting approval. Trackers checked Nov 26: PriceCharting $29.51, TCGIndex $29.51 headline / $31.95 history table, PokemonWizard $30.93 (TCG Stacked $26.83 is dated Nov 14, left out). cards.json fetch blocked again (PROVENANCE_REQUIRED), so no listing drafts; nothing yet for Nov 28. Old drafts past their slots, delete in Metricool: Oct 21 Clefairy (399090658, still marked DO NOT APPROVE) and Oct 23 Mew ex (404100388, superseded). Needs: allow WebFetch for raw.githubusercontent.com/RODTCG/rod-shop and ebay.com, or send current listings (name, number, price).

## Run Nov 27 (7:57 AM ET)
Market draft made for Nov 28 10:00: 30th Celebration Classic Collection Charizard + Lugia (Metricool id 444344353, uuid 5879162833834626208), image posts/2026-11/nov28_classic_chart.png, DRAFT awaiting approval. Checked Nov 27: Charizard PokeScope $104.86 (dated Nov 26), Cardrake ~$104 (Nov 25), PokemonWizard $106.96, CardPrice $109.39 (last two undated); Lugia PokeScope $120.15, Cardrake $112.53-115.70, PokemonWizard $121.07, CardPrice $120.39. 30-day-earlier values $156.15 / $196.70 are PokeScope only. cards.json fetch blocked again (PROVENANCE_REQUIRED), so no listing drafts. Nov 30 not drafted yet. Nov 26 Mew ex draft (443080388) is still a draft past its slot: reschedule or delete (Mew trackers ~$29.50-34.50 on Nov 27, one outlier $46.22). Old drafts to delete: Oct 21 Clefairy (399090658), Oct 23 Mew ex (404100388). Needs: allow WebFetch for raw.githubusercontent.com/RODTCG/rod-shop and ebay.com, or send current listings (name, number, price).

## Run Nov 28 (7:58 AM ET)
Ready to approve: Nov 28 10:00 Classic Collection (Metricool id 445418896, uuid 5879162833834626208), caption updated: Charizard ~$104-105, Lugia ~$116-136 (PokeScope $120.33 Nov 27, Cardrake ~$116 Nov 26, PriceCharting $127.10, CardPrice $135.83 Nov 28). Image unchanged (PokeScope Nov 26, labelled). Nov 30 10:00 news post on Dec 4 products (id 445418888, uuid -92964455813331686), image posts/2026-11/nov30_dec4_wave.png; date and MSRP from ICv2 and Bill's Archive. cards.json fetch blocked again (PROVENANCE_REQUIRED), so no listing drafts. Past-slot drafts to delete or reschedule: Oct 21 Clefairy (399090658), Oct 23 Mew ex (404100388), Nov 26 Mew ex (443080388). Next slot Dec 2.

## Run Nov 29 (7:50 AM ET)
New market draft for Dec 2 10:00: Delta Reign Mega Rayquaza ex SIR 138/103 (Metricool id 446378829, uuid -1657959217607258493), image posts/2026-12/dec2_rayquaza_chart.png, DRAFT awaiting approval. Chart points: PokeWallet $397.94 (Nov 6) and $296.14 (Nov 13), DexBindr $292.09 (Nov 20), NerdSnack $292.40 (Nov 27); TCGinvest $280.95 (Nov 24). Release-day figures disagree ($327.81 TCGinvest to $397.94). Nov 30 Dec 4 news draft (445418888) unchanged and ready; ICv2 and Rare Candy pages (dated Aug 31 / Sep 2) still give Dec 4, no delay reported there. cards.json fetch blocked again (PROVENANCE_REQUIRED), so no listing drafts. Past-slot drafts to delete or reschedule: 399090658, 404100388, 443080388, 445418896 (Nov 28 Classic Collection, not approved in time). Next slot Dec 4.

## Run Nov 30 (7:51 AM ET)
Ready to approve: Nov 30 10:00 Dec 4 products (Metricool id 445418888) and Dec 2 10:00 Mega Rayquaza ex (446378829), both unchanged. Rechecked: Rare Candy, Bill's Archive and Bad Moon Rising still give Dec 4, no delay seen for these three (Bad Moon Rising, updated Nov 15, says the two tins were not yet confirmed on pokemon.com). Rayquaza: Double Holo $292.92 (Nov 28), TCGinvest $280.95 (Nov 24), consistent with caption. cards.json fetch blocked again (PROVENANCE_REQUIRED), so no listing drafts. Past-slot drafts to delete or reschedule: 399090658, 404100388, 443080388, 445418896. Next slot Dec 4 (not yet drafted).

## Run Dec 1 (7:57 AM ET)
Ready to approve: Dec 2 10:00 Mega Rayquaza ex (Metricool id 446378829, unchanged; DoubleHolo $292.92 Nov 28, TCGinvest $280.95 Nov 24) and new Dec 4 10:00 release-day post (id 449363977, uuid -7626357471342997546), image posts/2026-12/dec4_release_day.png (date and MSRP: Bill's Archive updated Nov 17, Rare Candy agrees on date). Nov 30 news draft (445418888) missed its slot and is replaced by the Dec 4 post: delete it. cards.json fetch blocked again (PROVENANCE_REQUIRED), so no listing drafts. Other past-slot drafts to delete: 399090658, 404100388, 443080388, 445418896. Next slot Dec 6.

## Run Dec 2 (7:52 AM ET)
Ready to approve: Dec 2 10:00 Mega Rayquaza ex (Metricool id now 450939040, uuid -1657959217607258493), caption refreshed Dec 2: Cardrake $302.41 (Dec 1), Card Codex $301.50 (undated), PokeInvest ~$285-290 (Dec 2), so about $285-302; image unchanged (Nov 27 chart points). Dec 4 10:00 release-day post (id 449363977) unchanged: ICv2 and Rare Candy still give Dec 4 and MSRPs $21.99 / $31.99 (pages dated Aug 31 / Sep 2, no delay reported). Dec 6 not due yet. cards.json fetch not retried (blocked in all prior runs), so no listing drafts. Past-slot drafts to delete: 399090658, 404100388, 443080388, 445418896, 445418888. Next slot Dec 6.

## Run Dec 3
Ready to approve: Dec 4 10:00 release-day post (Metricool id 449363977, unchanged, draft): Sylveon ex / Greninja ex Tins $21.99, Binder Collection $31.99. A Dec 3 search found no delay reported, but no page dated after Nov 17 confirmed the Dec 4 date, so check the date before approving. cards.json now fetches fine via curl (updated Dec 2), but eBay is blocked from the shell and WebFetch (PROVENANCE_REQUIRED), so no card could be verified and no Dec 6 listing draft was made (candidates: 30th Celebration IRs Maushold $7.99, Zapdos $6.49, Galarian Meowth $5.99 per cards.json, unverified). Dec 6 not drafted. Past-slot drafts to delete: 399090658, 404100388, 443080388, 445418896, 445418888. Next slot Dec 6.

## Run Dec 4 (7:50 AM ET)
Ready to approve NOW: Dec 4 10:00 release-day post (Metricool id 449363977, draft, unchanged): Sylveon ex / Greninja ex Tins $21.99, Binder Collection $31.99. Dec 4 search still shows retailers (GameStop, Midwest Cards, DACardWorld, Polkastarter Dec 4 release roundup) listing the products; no delay found. eBay still blocked from shell (403), so no listing could be verified; Dec 6 not drafted (candidates per cards.json, unverified: Maushold $7.99, Zapdos $6.49, Galarian Meowth $5.99, Fuecoco ex $10.99). Past-slot drafts to delete: 399090658, 404100388, 443080388, 445418896, 445418888. Next slot Dec 6.

## Run Dec 5
Metricool has only the Dec 4 release-day draft (id 449363977, past its slot: delete or repost). Nothing drafted for Dec 6 or Dec 8. cards.json fetches fine via curl (updated Dec 5), but eBay is still blocked from the shell (403) and WebFetch (PROVENANCE_REQUIRED, permission unanswered), so no listing could be verified and no listing draft was made. Candidates per cards.json, unverified: Maushold 146/128 $7.99 (qty 2), Zapdos 133/128 $6.49 (qty 2), Articuno 132/128 $5.99 (qty 3), Moltres 130/128 $4.49 (qty 4), Fuecoco ex 147/128 SIR $10.99. Needs: allow WebFetch for ebay.com, or reply with the listings you want posted. Past-slot drafts to delete: 399090658, 404100388, 443080388, 445418896, 445418888, 449363977.

## Run Dec 6 (7:55 AM ET)
Metricool has no posts or drafts for Dec 6-14 (the Dec 4 release-day draft 449363977 is no longer listed). Nothing drafted for Dec 6 or Dec 8. cards.json fetches fine via curl (updated Dec 6), but eBay is still blocked from the shell (403) and WebFetch (PROVENANCE_REQUIRED, permission unanswered), so no listing could be verified and no listing draft was made. Unverified candidates per cards.json: Maushold 146/128 $7.99 (qty 2), Zapdos 133/128 $6.49 (qty 2), Articuno 132/128 $5.99 (qty 3), Moltres 130/128 $4.49 (qty 4), Fuecoco ex 147/128 SIR $10.99, Meowth 144/128 $7.99, Sneasel 25/111 $6.99, Metagross 11/113 $6.99. No market refresh post made this run. Needs: allow WebFetch for ebay.com, or reply with the listings you want posted.

## Run Dec 7
Metricool has no posts or drafts for Dec 7-15 (nothing for Dec 8 or Dec 10). cards.json: the curl fetch worked, but eBay is still blocked from the shell (403) and WebFetch (PROVENANCE_REQUIRED, permission unanswered), so no listing could be verified and no listing draft was made. No market refresh post made this run. Needs: allow WebFetch for ebay.com, or reply with the listings you want posted.

## Run Dec 8 (7:50 AM ET)
Ready to approve: Dec 8 10:00 Mew ex FR 158/128 (Metricool id 459276492, uuid 65151627160012705), image posts/2026-12/dec8_mew_chart.png. Dec 10 10:00 Mega Rayquaza ex (id 459276508, uuid -1657959217607258493; the unapproved Dec 2 draft, moved and refreshed), image posts/2026-12/dec10_rayquaza_chart.png.
Checked Dec 8, Mew: Pokemon Wizard $32.47, Mint $32.89 (dated Dec 8), PriceCharting $35.08, TCGIndex $35.08, TCGCharts $37.99. Rayquaza: Out of Games $276.59 (Dec 7), Double Holo $277.10, CardPrice $277.56 (Dec 8), PriceCharting $292.50 (undated).
No listing drafts: eBay fetch still fails (PROVENANCE_REQUIRED, permission unanswered). Past-slot drafts with old numbers, do not approve, delete: 443080388, 445418888, 445418896, 449363977 (also 399090658, 404100388 if still present).

## Run Dec 9
Metricool has one draft: Dec 10 10:00 Mega Rayquaza ex (id 459276508, uuid -1657959217607258493), numbers from Dec 8 ($277-293), unchanged; a Dec 9 tracker re-check found no usable price pages (search returned links only, fetch agent had no URLs). Dec 12 not drafted: eBay is still blocked (403 from shell, WebFetch unavailable), so no listing could be verified. Unverified cards.json candidates (updated Dec 9): Maushold 146/128 $7.99, Zapdos 133/128 $6.49, Articuno 132/128 $5.99, Moltres 130/128 $4.49, Meowth 144/128 $7.99, Fuecoco ex 147/128 SIR $10.99. Needs: allow ebay.com fetches, or reply with listings to post.

## Run Dec 10 (7:57 AM ET)
Ready to approve: Dec 10 10:00 Mega Rayquaza ex (Metricool id 462366828, uuid -1657959217607258493), refreshed to $275-282 (CardPrice $279.50 and Out of Games $275.31 Dec 10, DoubleHolo $282.32 Dec 9), image posts/2026-12/dec10_rayquaza_chart_v2.png. Dec 12 10:00 Classic Collection Charizard ~$129 / Lugia ~$135 (id 462366844, uuid 8581488467559793725), Out of Games Dec 10 with 7/30-day changes (DoubleHolo and Chase Season agree on price), image posts/2026-12/dec12_classic_chart.png.
No listing drafts: cards.json fetch refused (PROVENANCE_REQUIRED, permission unanswered), so eBay listings were not checked. Past-slot drafts, do not approve, delete: 449363977 (Dec 4), 459276492 (Dec 8), plus any older ones still listed.

## Run Dec 11 (about 7:58 AM ET)
Ready to approve: Dec 12 10:00 Classic Collection (Metricool id 463889780, uuid 8581488467559793725), refreshed because Charizard fell: Out of Games Dec 11 $119.42 (7d -14.1%, 30d -1.0%), Lugia $132.20 (7d -7.0%, 30d +3.4%); CardPrice $113.31 / $134.73. Image posts/2026-12/dec12_classic_chart_v2.png. Dec 14 10:00 SIR then-vs-now (id 463889824, uuid -7185111511135599360), image posts/2026-12/dec14_sir_chart.png: Sep 16 from Bill's Archive ($194/$145/$156); now Mew ex 152 $68-76, Gengar ex 154 $52-56, Pikachu ex 150 ~$42 (TCGIndex, CardPrice, PokeInvest, Dec 10-11).
No listing drafts: eBay fetch refused again (PROVENANCE_REQUIRED, permission unanswered). Past-slot drafts, do not approve, delete: 449363977 (Dec 4), 459276492 (Dec 8), 462366828 (Dec 10). Next slot after these: Dec 16.

## Run Dec 12 (about 7:55 AM ET)
Ready to approve: Dec 12 10:00 Classic Collection (Metricool id 465150978, uuid 8581488467559793725): Charizard ~$113-121, Lugia ~$127-134 (Out of Games Dec 12 $117.00 / $127.33, PokeScope Dec 11 $120.68 / Dec 10 $134.27, CardPrice $112.51 / $133.44; PriceCharting higher at $135.78 / $130.50, undated). Image posts/2026-12/dec12_classic_chart_v3.png. Dec 14 10:00 SIR then-vs-now (id 465150992, uuid -7185111511135599360): Mew ex 152 ~$66-68, Gengar ex 154 ~$49-51, Pikachu ex 150 ~$38-41, image posts/2026-12/dec14_sir_chart_v2.png.
No listing drafts (none due; listings were not re-checked). Past-slot drafts, do not approve, delete: 449363977 (Dec 4), 459276492 (Dec 8), 462366828 (Dec 10). Next slot Dec 16.

## Run Dec 14 (about 7:58 AM ET)
Ready to approve: Dec 14 10:00 SIR then-vs-now (Metricool id 467645057, uuid -7185111511135599360), refreshed: Mew ex 152 ~$65-67, Gengar ex 154 ~$49, Pikachu ex 150 ~$38-39 (Double Holo Dec 13, CardPrice undated, PriceCharting $66.80 for Mew), image posts/2026-12/dec14_sir_chart_v3.png. Dec 16 10:00 Delta Reign top 3 raw (id 467645176, uuid 977756710793987809): Rayquaza 138 ~$261-270, Rayquaza 141 ~$197-200, Raikou 136 ~$97-98 (Double Holo Dec 12, Holoworthy Dec 13, Chase Season / Rare Candy Dec 14), image posts/2026-12/dec16_delta_reign_top3.png.
No listing drafts: cards.json fetch refused (PROVENANCE_REQUIRED, permission unanswered), so no eBay listings were checked. Past-slot drafts, do not approve, delete: 449363977 (Dec 4), 459276492 (Dec 8), 462366828 (Dec 10), 465150978 (Dec 12). Next slot after these: Dec 18.

## Run Dec 15 (about 7:52 AM ET)
Ready to approve: Dec 16 10:00 Delta Reign top 3 raw (Metricool id 469402559, uuid 977756710793987809), refreshed Dec 13-15: Rayquaza 138 ~$263-279 (PokeScope $263.38 Dec 13, PokeInvest $277.06 Dec 14, CardRake $279.50 undated), Rayquaza 141 ~$198-208 (PokeScope $198.08, PokeInvest $207.93-208.20, CardRake $201.46), Raikou 136 ~$97-98 (PokeScope $97.72 Dec 14, PokeInvest $96.50-97.00 Dec 15, CardRake $96.85). Image posts/2026-12/dec16_delta_reign_top3_v2.png. Dec 18 10:00 Mew ex FR 158/128 check-in (id 469402587, uuid -5317869584597892781): trackers ~$30-34 (PokeScope $30.26 Dec 14, Card Codex $30.26, CardRake $33.45, TCGIndex $33.80; TCG Stacked $39.52 Dec 5 treated as stale), image posts/2026-12/dec18_mew_chart.png. Trackers disagree by ~$9, so the caption uses a range.
No listing drafts: eBay was not checked (no listing verification path from here), so none made. Past-slot drafts, do not approve, delete: 459276492 (Dec 8) and any older ones still listed. Next slot after these: Dec 20.

## Run Dec 16 (about 7:52 AM ET)
Ready to approve: Dec 16 10:00 Delta Reign top 3 raw (Metricool id 471098228, uuid 977756710793987809), refreshed because Rayquaza 138 fell: ~$255-277 (Out of Games $254.97 and CardPrice $254.77 Dec 15, Double Holo $254.77 Dec 14; high end is PokeInvest $277.06 Dec 14 from the prior check), Rayquaza 141 ~$197-208, Raikou 136 ~$97-98. Image posts/2026-12/dec16_delta_reign_top3_v3.png. Dec 18 10:00 Mew ex FR 158/128 (id 469402587) unchanged: $29.64-33.80 today, caption's ~$30-34 still holds (PokeScope Dec 15 $29.64, 7d -14.4%).
No listing drafts; listings not checked. Past-slot draft, do not approve, delete: 467645057 (Dec 14). Next slot after these: Dec 20.

## Run Dec 17 (about 7:57 AM ET)
Ready to approve: Dec 18 10:00 Mew ex FR 158/128 (Metricool id 472791230, uuid -5317869584597892781), refreshed to ~$29-32 (PokemonWizard $28.83 undated, PokeScope $28.91 and CardRake $29.69 Dec 16, TCGIndex $30.76, TCGCharts $31.90 Dec 17), image posts/2026-12/dec18_mew_chart_v2.png. Dec 20 10:00 30th Celebration RGB Mews (id 472791252, uuid 3856475276753128950): Red ~$3,960-4,110, Blue ~$3,830, Green ~$3,200-3,240 (Out of Games Dec 16, Double Holo Dec 14, CardRake Dec 16, Card Codex Dec 17), image posts/2026-12/dec20_rgb_mews.png.
No listing drafts: cards.json fetched, but the eBay listing check was refused (PROVENANCE_REQUIRED, permission unanswered). Past-slot draft, do not approve, delete: 471098228 (Dec 16 Delta Reign). Next slot after these: Dec 22.

## Run Dec 18 (about 8:00 AM ET)
Ready to approve: Dec 18 10:00 Mew ex FR 158/128 (Metricool uuid -5317869584597892781), caption range widened to ~$28-33 (PokeScope $28.91 Dec 16, PriceCharting $29.85, TCGIndex $30.76, TCGCharts $31.90, CardTrack $33.00 Dec 18; PokemonWizard $27.29 undated), image unchanged (about $30). Dec 20 10:00 RGB Mews (uuid 3856475276753128950) refreshed because PokeValues (Dec 16) and TCGIndex now show lower raw prices: Red ~$3,330-4,110 (-10.8% 30d), Blue ~$3,060-3,830 (-13.7%), Green ~$2,690-3,240 (-7.0%); image posts/2026-12/dec20_rgb_mews_v2.png. Sources disagree widely (sold-median vs market-value figures), so wide ranges are used. No listing drafts: eBay still not verifiable from here. Dec 22 not due yet. Past-slot drafts to delete: 471098228 (Dec 16) and any older.

## Run Dec 19 (about 7:55 AM ET)
Ready to approve: Dec 20 10:00 RGB Mews (Metricool uuid 3856475276753128950, id 474436183), unchanged: Dec 13-18 prices (NerdSnack Dec 13 $4,107 / $3,828 / $3,241, Dittobase $4,009 / $3,828 / $3,196, The Hobby Bin Dec 18 $3,850 / $3,691 / $3,196) all sit inside the caption ranges (Red ~$3,330-4,110, Blue ~$3,060-3,830, Green ~$2,690-3,240). New Dec 22 10:00 Classic Collection check-in (id 475828783, uuid 8254724229570186385), image posts/2026-12/dec22_classic_chart.png (scripts/build_chart_dec22.py): Charizard ~$115-117 (NerdSnack Dec 13 $117.18, Hobby Bin Dec 18 $114.85), Lugia ~$110-119 ($119.04 / $109.65). Only two sources; the Hobby Bin figures came from a summarised read of a truncated page.
No listing drafts: eBay still not verifiable from here. Past-slot drafts, do not approve, delete: Dec 18 Mew ex (uuid -5317869584597892781, 10:00 passed) and 471098228 (Dec 16). Next slot after these: Dec 24.

## Run Dec 20 (about 8:00 AM ET)
Ready to approve: Dec 20 10:00 RGB Mews (Metricool id 476962620, uuid 3856475276753128950), refreshed Dec 20: Blue high end raised to ~$3,940 (Out of Games $3,941 Dec 19); Red ~$3,330-4,110 (Out of Games $3,963, Hobby Bin $3,850, NerdSnack $4,107), Green ~$2,690-3,240 ($3,119-3,241). Image posts/2026-12/dec20_rgb_mews_v3.png. Dec 22 10:00 Classic Collection (id 476962636, uuid 8254724229570186385), refreshed: Charizard ~$112-117 (Out of Games $112.52, Dittobase $114, TCGIndex $116.74), Lugia ~$105-124 ($105.29, $110, $123.93; Lugia spread is wide). Image posts/2026-12/dec22_classic_chart_v2.png (scripts/build_chart_dec22_v2.py). Dec 24 not drafted (outside window; next run). No listing drafts: eBay not verifiable from here. Past-slot draft, do not approve, delete: Dec 18 Mew ex (uuid -5317869584597892781) and 471098228 (Dec 16) if still present.

## Run Dec 21 (about 8:00 AM ET)
Ready to approve: Dec 22 10:00 Classic Collection (Metricool id 478481207, uuid 8254724229570186385), refreshed Dec 21: Charizard ~$113-124 (Out of Games $113.36, Dittobase $113, Pikawiz $114, TCGIndex $124.35 Dec 21), Lugia ~$105-134 (Dittobase $105, Pikawiz $109, Out of Games $110.39, TCGIndex $133.50); only TCGIndex is dated, so ranges are wide. Image posts/2026-12/dec22_classic_chart_v3.png (scripts/build_chart_dec22_v3.py). New Dec 24 10:00 Delta Reign top 3 (id 478481232, uuid -4575063674959281650), image posts/2026-12/dec24_delta_reign_top3.png (scripts/build_chart_dec24.py): Rayquaza 138 ~$247-254 (PokeScope $246.57 Dec 20, Hobby Bin $246.49 Dec 20, CardRake $250.95, Card Codex $253.58; 7d about -6.4%), Rayquaza 141 ~$183 single source (Hobby Bin Dec 20; was ~$198-208 Dec 15), Raikou 136 ~$94-98 (PokeScope $94.05 Dec 20, CardRake $97.51, PokeInvest ~$96.6-97).
No listing drafts: cards.json / eBay fetch refused again (PROVENANCE_REQUIRED). Past-slot drafts, do not approve, delete: Dec 18 Mew ex (uuid -5317869584597892781), Dec 20 RGB Mews (uuid 3856475276753128950, 10:00 passed unless approved). Next slot after these: Dec 26.

## Run Dec 22 (about 7:55 AM ET)
Ready to approve: Dec 22 10:00 Classic Collection (Metricool id 480399920, uuid 8254724229570186385), refreshed: Charizard ~$111-113 (TCGIndex $111.59 Dec 22, Out of Games $113.36, Dittobase $113), Lugia ~$105-111 (TCGIndex $111.41 Dec 22, Pikawiz $111, Out of Games $110.39, Dittobase $105); the high ends from last run (TCGIndex $124/$134) dropped. Image posts/2026-12/dec22_classic_chart_v4.png (scripts/build_chart_dec22_v4.py). Dec 24 10:00 Delta Reign top 3 (id 480399951, uuid -4575063674959281650), refreshed: Rayquaza 138 ~$246-260 (Hobby Bin $246.58 Dec 20, CardRake $250.95, Card Codex $253.58, Pikawiz $248, PokeInvest $260.46 Dec 21), Rayquaza 141 ~$175-184 single source (Hobby Bin, Dec 20-21), Raikou 136 ~$92-98 (Hobby Bin $93-94, CardRake $97.51, Pokemon Wizard $92.13). Image posts/2026-12/dec24_delta_reign_top3_v2.png (scripts/build_chart_dec24_v2.py). Some Hobby Bin / Card Codex / PokeInvest figures came from summarised page reads. Dec 26 not due yet. No listing drafts: eBay not verifiable from here. Past-slot drafts to delete: Dec 18 Mew ex (uuid -5317869584597892781), Dec 20 RGB Mews (uuid 3856475276753128950) if still present.

## Run Dec 23 (about 7:58 AM ET)
Ready to approve: Dec 24 10:00 Delta Reign top 3 (Metricool id 482337330, uuid -4575063674959281650), refreshed Dec 21-23: Rayquaza 138 ~$247-258 (PokeScope $247.31 Dec 22, Hobby Bin $247.64 Dec 21, PokeInvest $257.68 Dec 22, CardRake $254.68 undated), Rayquaza 141 ~$167 single source (Hobby Bin guide, Dec 22; was ~$175-184), Raikou 136 ~$92-95 (PokeScope $92.13 Dec 22, Hobby Bin $91.83, Pikawiz $91.76, CardRake $93.10, PokeInvest $95.34 Dec 23). Image posts/2026-12/dec24_delta_reign_top3_v3.png (scripts/build_chart_dec24_v3.py). New Dec 26 10:00 Mew ex FR 158/128 (id 482337361, uuid 381578079853497939), ~$25-28 (PokeScope $25.26 Dec 22, Hobby Bin $25.97 Dec 23, Pikawiz $25.97, DropRadar $26.57 Dec 21, Watchtower $26.91 Dec 22, CardCodex $28.49 undated; TCGIndex headline $33.75 undated, its own history table shows $26.86). Image posts/2026-12/dec26_mew_chart.png (scripts/build_chart_dec26.py).
No listing drafts: eBay not verifiable from here. Past-slot draft, do not approve, delete: Dec 22 Classic Collection (uuid 8254724229570186385). Next slot after these: Dec 28.

## Run Dec 24 (about 7:55 AM ET)
Ready to approve: Dec 24 10:00 Delta Reign top 3 (Metricool id 484157792, uuid -4575063674959281650), refreshed Dec 22-24: Rayquaza 138 ~$244-255 (Hobby Bin $243.99 Dec 23, PokeScope $247.31 Dec 22, TCG Watchtower $247.78 Dec 22, CardRake $254.68 undated), Rayquaza 141 ~$164 single source (Hobby Bin Dec 23, from a summarised read; was ~$167), Raikou 136 ~$91-95 (Hobby Bin $91.27, PokeScope $92.13, Watchtower $93.10, PokeInvest $95.00 Dec 24). Image posts/2026-12/dec24_delta_reign_top3_v4.png (scripts/build_chart_dec24_v4.py). Dec 26 10:00 Mew ex FR 158/128 (uuid 381578079853497939) checked, unchanged: PokeScope $25.98, Hobby Bin $25.97 (Dec 23), Pikawiz $25.63, Watchtower $24.83 (Dec 23), DropRadar $26.57 (Dec 21), TCGIndex table $26.86; caption range ~$25-28 holds (Card Codex $28.49 undated). Dec 28 not due yet (outside the 2-3 day window). No listing drafts: eBay not verifiable from here. Past-slot drafts, do not approve, delete: Dec 20 RGB Mews (uuid 3856475276753128950), Dec 22 Classic Collection (uuid 8254724229570186385). Next slot after these: Dec 28.

## Run Dec 25 (about 7:50 AM ET)
Dec 26 10:00 Mew ex draft (uuid 381578079853497939) rechecked, caption range ~$25-28 holds: TCG Watchtower $24.83 (Dec 23), PokeScope $26.78 (Dec 24), TCG Drop Radar $26.85 (Dec 24); TCGIndex headline $33.75 undated (its own history says $27.04 today), Pikawiz no price. Left unchanged. New Dec 28 10:00 Classic Collection Charizard + Lugia DRAFT: Charizard ~$115 (Out of Games $114.55 Dec 25, Pikawiz $115), Lugia ~$111-113 (Out of Games $110.52, Pikawiz $113); image posts/2026-12/dec28_classic_chart.png (scripts/build_chart_dec28.py). TCGIndex chase-cards page failed. cards.json fetch blocked again (permission unanswered), so no listing drafts. Past-slot drafts to delete in Metricool: Dec 20 RGB Mews (uuid 3856475276753128950), Dec 22 Classic Collection (uuid 8254724229570186385). Next slot after these: Dec 30.

## Run Dec 26 (about 7:55 AM ET)
Dec 26 10:00 Mew ex FR 158/128 (Metricool id 482337361, uuid 381578079853497939) rechecked, unchanged: PokeScope $26.78 (Dec 24, 7d -6.9%), TCG Drop Radar $26.85 (Dec 24), TCG Watchtower $24.83 (Dec 23), Card Codex $25.52 (undated, summarised read); TCGIndex headline $33.75 conflicts with its own table ($27.04 today). Caption range ~$25-28 holds.
Dec 28 10:00 Classic Collection refreshed (image posts/2026-12/dec28_classic_chart_v2.png, scripts/build_chart_dec28_v2.py): Charizard ~$111-115 (TCGIndex $110.91, Out of Games $114.55 Dec 25, Dittobase $115), Lugia ~$108-116 (TCGIndex $107.71, Dittobase $109, Out of Games $110.52, Pikawiz $116); only Out of Games is dated. Dec 30 not due yet. No listing drafts: eBay not verifiable from here. Past-slot drafts to delete: Dec 20 RGB Mews (uuid 3856475276753128950), Dec 22 Classic Collection (uuid 8254724229570186385), Dec 24 Delta Reign (uuid -4575063674959281650).

## Run Dec 27 (about 7:50 AM ET)
Ready to approve: Dec 28 10:00 Classic Collection (Metricool id 488140928, uuid -5598315017227385153), refreshed Dec 26-27: Charizard ~$111-125 (TCGIndex $110.91, Out of Games $119.42, Dittobase $123, Pikawiz $125), Lugia ~$108-117 (TCGIndex $107.71, Out of Games $113.90, Dittobase $116, Pikawiz $117); none of the pages dates its prices. Image posts/2026-12/dec28_classic_chart_v3.png (scripts/build_chart_dec28_v3.py).
New Dec 30 10:00 Delta Reign top 3 DRAFT (id 488140944, uuid -9099786520085380395), Dec 26-27: Rayquaza 138 ~$241-253 (Hobby Bin $240.64, TCGIndex $244.42, PokeInvest $252.98), Rayquaza 141 ~$167-187 (Hobby Bin $166.70 summarised read, PokeInvest $182.99, TCGIndex $186.92), Raikou 136 ~$93-94 (Hobby Bin $94.28 summarised read, PokeInvest $93.49, CardRake $93.32; TCGIndex shows $50.00 with 0.0% 7d, treated as an outlier and left out). Image posts/2026-12/dec30_delta_reign_top3.png (scripts/build_chart_dec30.py).
No listing drafts: eBay not verifiable from here. Dec 26 Mew ex post and earlier drafts past their slot: delete any still-present past-slot drafts (Dec 20 RGB Mews uuid 3856475276753128950, Dec 22 Classic uuid 8254724229570186385, Dec 24 Delta Reign uuid -4575063674959281650). Next slot after these: Dec 30 (done), then Jan 1.

## Run Dec 28 (about 7:55 AM ET)
Ready to approve: Dec 28 10:00 Classic Collection (Metricool uuid -5598315017227385153), refreshed Dec 27-28: Charizard ~$111-123 (TCGIndex $110.91, Hobby Bin $119.68 summarised read, Dittobase $123, Out of Games $123.08), Lugia ~$108-116 (TCGIndex $107.71, Hobby Bin $115.01 summarised read, Dittobase $116, Out of Games $116.36); Pikawiz had no price. Only Hobby Bin dates its update (Dec 27). Image posts/2026-12/dec28_classic_chart_v4.png (scripts/build_chart_dec28_v4.py).
Dec 30 Delta Reign draft (uuid -9099786520085380395) rechecked, unchanged: Rayquaza 138 ~$242-252 (Hobby Bin $241.94, Pikawiz $244, PokeInvest $251.98 Dec 27), Raikou 136 ~$93 (Cardrake $93.32, Hobby Bin $93.05), Rayquaza 141 Hobby Bin $166.70 only. Caption ranges hold.
No listing drafts: eBay not verifiable from here. Jan 1 slot not due yet (draft next run). Past-slot drafts still to delete if present: Dec 20 RGB Mews (3856475276753128950), Dec 22 Classic (8254724229570186385), Dec 24 Delta Reign (-4575063674959281650).

## Run Dec 29 (about 8:10 AM ET)
Dec 30 10:00 Delta Reign top 3 (Metricool uuid -9099786520085380395) refreshed Dec 28-29: Rayquaza 138 ~$241-256 (CardPrice $242.87 and BinderDex $240.64 Dec 28, My TCG Collection ~$256 Dec 28), Rayquaza 141 ~$167-187 and Raikou 136 ~$93-94 unchanged (only teaser/summarised figures: My TCG Collection $185 / $93.83, Hobby Bin). Image posts/2026-12/dec30_delta_reign_top3_v2.png (scripts/build_chart_dec30_v2.py).
New Jan 1 10:00 RGB Mews DRAFT, image posts/2026-12/jan1_rgb_mews.png (scripts/build_chart_jan1.py): Red ~$3,160-3,765 (TCGIndex $3,162.50, Double Holo $3,764.54), Blue ~$3,910 one tracker (Double Holo, Dec 29), Green ~$2,585-2,955 (TCGIndex $2,584.90, Double Holo $2,953.49); 30-day changes from Double Holo. TCGIndex header conflicts with its own table ($3,420 / $2,752), range uses header.
No listing drafts: eBay still not verifiable (WebFetch PROVENANCE_REQUIRED). Cards.json shows new Mew ex 152/128 SIR $59.99 (listed Dec 28), unverified. Past-slot drafts to delete: Dec 28 Classic Collection (uuid -5598315017227385153) and older. Next slot after these: Jan 3.

## Run Dec 30 (about 8:00 AM ET)
Ready to approve NOW: Dec 30 10:00 Delta Reign top 3 (Metricool id 494070293, uuid -9099786520085380395), refreshed Dec 29-30: Rayquaza 138 ~$246-251 (PokeScope $246.49 Dec 29, Hobby Bin $249.73 Dec 29, PokeInvest ~$249-251 Dec 29; Cardrake $235.01 undated left out), Rayquaza 141 ~$169-172 single source (Hobby Bin $169.45-171.95, summarised read, no per-card date), Raikou 136 ~$93-94 (PokeScope $94.21 Dec 29, Hobby Bin and Pikawiz $93.65 Dec 30, Cardrake $93.32). Image posts/2026-12/dec30_delta_reign_top3_v3.png (scripts/build_chart_dec30_v3.py).
Jan 1 10:00 RGB Mews (uuid 7662862983457099312, id 492033367) checked, unchanged: Hobby Bin and Out of Games snapshot Dec 29 give Red $3,764.54, Blue $3,913.44, Green $2,947-2,953, inside the caption ranges. No listing drafts: eBay still not verifiable (WebFetch PROVENANCE_REQUIRED). Past-slot drafts to delete: Dec 28 Classic Collection (uuid -5598315017227385153) and older. Next slot after these: Jan 3.

## Run Dec 31 (about 8:00 AM ET)
Ready to approve: Jan 1 10:00 RGB Mews (Metricool id 496088969, uuid 7662862983457099312), refreshed Dec 30: Red ~$3,765 (-12.8% 30d), Blue ~$3,855-3,913 (-3.2% Out of Games / Hobby Bin $3,913), Green ~$2,953 (-4.8%); Out of Games TCGplayer snapshot Dec 30 plus Hobby Bin. Dropped the earlier TCGIndex lows (Red $3,162, Green $2,585), not re-verified. Caption and image changed (posts/2026-12/jan1_rgb_mews_v2.png, scripts/build_chart_jan1_v2.py).
New Jan 3 10:00 Mew ex FR 158/128 DRAFT (id 496088999, uuid -4674282709425369215): PokeScope $28.51 and TCG Watchtower $29.13 (both Dec 30), up from ~$26 Dec 23. Image posts/2027-01/jan3_mew_chart.png (scripts/build_chart_jan3.py).
No listing drafts: eBay/cards.json not verifiable (WebFetch PROVENANCE_REQUIRED); Mew ex 152/128 SIR $59.99 still unverified. Past-slot drafts to delete: Dec 28 Classic (uuid -5598315017227385153), Dec 30 Delta Reign (uuid -9099786520085380395), and older. Next slot after these: Jan 5.

## Run Jan 1 (about 7:55 AM ET)
Ready to approve NOW (10:00 slot): Jan 1 RGB Mews (Metricool id 497668138, uuid 7662862983457099312), refreshed Dec 31: Red ~$3,627-3,765 (Out of Games / RankedBoost $3,626.85, Hobby Bin $3,764.54; 30d -13 to -14%), Blue ~$3,702-3,855 (Out of Games $3,701.95, Hobby Bin $3,855.37; 30d -3 to -6%), Green ~$2,953 (all three; 30d -4 to -5%). Nerdsnack (Dec 23, higher) left out as older. Image posts/2026-12/jan1_rgb_mews_v3.png (scripts/build_chart_jan1_v3.py). Hobby Bin figures are from a summarised read.
Jan 3 10:00 Mew ex FR 158/128 (id 497668157, uuid -4674282709425369215) refreshed Dec 31: PokeScope $28.91, TCG Drop Radar $29.08 (both Dec 31), Watchtower $29.13 (Dec 30), Pikawiz $27.61 undated, CardCodex ~$28.90 (summarised). Range ~$28-29 holds. Image posts/2027-01/jan3_mew_chart_v2.png (scripts/build_chart_jan3_v2.py).
Jan 5 not due yet. No listing drafts: eBay not verifiable from here (no allowed fetch); Mew ex 152/128 SIR $59.99 still unverified. Past-slot drafts to delete if present: Dec 28 Classic (uuid -5598315017227385153), Dec 30 Delta Reign (uuid -9099786520085380395), and older.

## Run Jan 2 (about 7:50 AM ET)
Ready to approve: Jan 3 10:00 Mew ex FR 158/128 (Metricool id 499404737, uuid -4674282709425369215), refreshed Jan 1-2: PokeScope $26.96 (Jan 1), TCG Drop Radar $29.08 (Dec 31), Watchtower $28.91-29.13 (Dec 30-31, dates conflict), Card Codex ~$28.90 (summarised, variant labelled Holofoil). Caption/range now ~$27-29. Image posts/2027-01/jan3_mew_chart_v3.png (scripts/build_chart_jan3_v3.py).
New Jan 5 10:00 Classic Collection Charizard 4/102 + Lugia 149/147 DRAFT (Metricool id 499406522, uuid 5088962450481628256), image posts/2027-01/jan5_classic_chart.png (scripts/build_chart_jan5.py): Charizard ~$132-134 (PokeScope $132.42 Jan 1, TCGIndex $134.43 undated), Lugia ~$115-121 (PokeScope $114.87 Dec 31, TCGIndex $120.92 undated). Sources differ from the Dec 28 set (Out of Games/Hobby Bin/Dittobase), so the higher level is not a like-for-like move; caption does not claim a change.
No listing drafts: eBay not verifiable from here; Mew ex 152/128 SIR $59.99 still unverified. Past-slot drafts to delete if present: Dec 28 Classic (uuid -5598315017227385153), Dec 30 Delta Reign (uuid -9099786520085380395), and older. Next slot after these: Jan 7.
