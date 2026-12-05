# Mock judge

Live BTC spot: ~$44,487 (CoinGecko simple price), ~$44,512 (CoinGecko 7-day chart), checked 5 Dec 2026 ~00:55 UTC. 24h -15.95%, 7d -25.6%. These numbers come from the build brief; I did not re-fetch them.

## Candidates

| # | Chars | Line |
|---|-------|------|
| 1 | 148 | BTC wicks to $40,000 by Dec 7: the lost $46k floor is now supply, and no real bid appears until leveraged longs are flushed before the Fed on Dec 9. |
| 2 | 132 | BTC bounces to $48,500 by Dec 8: a 25% weekly crash has exhausted forced sellers, and shorts chasing $44k get squeezed into the Fed. |
| 3 | 131 | BTC loses $42,000 within 48 hours: broken $46k support is now resistance and every bounce gets sold until leveraged longs are gone. |
| 4 | 129 | Bitcoin tags $40,000 before it reclaims $46,000: the crash left trapped longs, and the Fed on Dec 9 gives no reason to bid early. |
| 5 | 117 | BTC reclaims $46,000 within 72 hours as the 25% weekly flush exhausts sellers and the shorts become the crowded side. |
| 6 | 113 | Bitcoin chops under $46k until the Dec 9 Fed decision; the crash broke support and sellers outweigh any dip bids. |
| 7 | 114 | BTC prints $41,000 by Dec 7: after a 16% day, $46k is a ceiling and the next real bid sits at $42k-$40k, not here. |
| 8 | 118 | Bitcoin closes Dec 7 above $44,500: the 16% daily drop is a capitulation low, and dip buyers defend $42k into the Fed. |

(The shipped line is #1; its character count was measured with Python.)

## Pairwise judging (criteria in order)

- **#6 vs the rest:** #6 loses on criterion 2. "Chops under $46k" gives no level to check, so it fails.
- **#5 vs #2:** both commit to a bounce with a level and a timeframe. #2 is the more believable one, since $48,500 is the stated reclaim level. #5's reclaim of $46k in 72h is a smaller move but its signal is thin.
- **#8 vs #2:** #8's "closes above $44,500" is barely a call, because it is the current price. #2 wins.
- **#3 vs #7:** both have a level, a timeframe and a signal. #3 is generic and the $42k loss is already near. #7 says "next real bid", which is a better read of the crash.
- **#4 vs #1:** #4 has no date, only a sequence. #1 has a timestamp and a catalyst.
- **#1 vs #7:** both call a flush with a date. #1 names the $46k flip to supply, the leverage flush and the Fed date, so it carries more signal on criterion 3. $40,000 is a believable move of about 10% in two days after a 16% day.
- **#1 vs #2 (direction):** the trend is down and $46k is broken support, so the flush call is better supported than a bounce. #2 is a valid contrarian call but needs a reversal the data does not show.

## Winner

#1, at 148 characters:

> BTC wicks to $40,000 by Dec 7: the lost $46k floor is now supply, and no real bid appears until leveraged longs are flushed before the Fed on Dec 9.

It makes one call (direction, level, date), it is checkable, and the signal is the broken-floor-to-supply flip plus the leverage flush. It has one sentence and no two-way hedge. It differs from the competitors' $41.5k flush and $42k retest by calling the $40k round number with a date.
