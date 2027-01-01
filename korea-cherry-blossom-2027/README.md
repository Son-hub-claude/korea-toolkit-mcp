# When do cherry blossoms bloom in Korea? 27 years of official dates

Average, earliest and latest full bloom in 14 Korean cities, and how often each weekend of spring 2027 had good blossoms in the past. These are statistics of past records. **This is not a forecast for 2027.**

Check your own travel dates: https://koreaapi.dev/en/korea-cherry-blossom-2027 (also in [Korean](https://koreaapi.dev/cherry-blossom), [Japanese](https://koreaapi.dev/ja/kankoku-sakura-2027), [Traditional Chinese](https://koreaapi.dev/zh-tw/korea-cherry-blossom-2027), [Simplified Chinese](https://koreaapi.dev/zh/hanguo-yinghua-2027) and [Vietnamese](https://koreaapi.dev/vi/hoa-anh-dao-han-quoc-2027))

## Bloom dates, springs 2012–2026

| City | First flowers, average | Full bloom, average | Full bloom, earliest – latest | Full bloom in 2026 |
|---|---|---|---|---|
| Jeju | Mar 24 | **Mar 29** | Mar 22 – Apr 4 | Apr 3 |
| Daegu | Mar 26 | **Mar 30** | Mar 25 – Apr 8 | Mar 28 |
| Jinhae | Mar 25 | **Mar 31** | Mar 23 – Apr 9 | Mar 30 |
| Busan | Mar 26 | **Apr 1** | Mar 26 – Apr 11 | Apr 3 |
| Yeosu | Mar 27 | **Apr 1** | Mar 26 – Apr 11 | Apr 2 |
| Gwangju | Mar 28 | **Apr 1** | Mar 24 – Apr 12 | Mar 31 |
| Daejeon | Mar 30 | **Apr 3** | Mar 26 – Apr 15 | Mar 31 |
| Jeonju | Mar 28 | **Apr 3** | Mar 25 – Apr 16 | Mar 31 |
| Mokpo | Mar 30 | **Apr 3** | Mar 29 – Apr 16 | Apr 2 |
| Cheongju | Apr 1 | **Apr 4** | Mar 26 – Apr 20 | Mar 31 |
| Gangneung | Apr 2 | **Apr 5** | Mar 29 – Apr 16 | Apr 3 |
| Seoul | Apr 2 | **Apr 6** | Mar 29 – Apr 19 | Apr 1 |
| Suwon | Apr 5 | **Apr 8** | Mar 31 – Apr 19 | Apr 5 |
| Chuncheon | Apr 6 | **Apr 10** | Apr 3 – Apr 19 | Apr 8 |

## Weekend by weekend

Share (%) of the 15 springs 2012–2026 in which at least one day of these dates fell between 2 days before full bloom and 6 days after it. South to north. As a file: [weekends-2012-2026.csv](weekends-2012-2026.csv).

| City | Mar 20–21 | Mar 27–28 | Apr 3–4 | Apr 10–11 | Apr 17–18 |
|---|---|---|---|---|---|
| Jeju | 13 | **73** | 60 | 13 | 0 |
| Jinhae | 7 | 40 | **67** | 7 | 0 |
| Busan | 0 | 40 | **73** | 13 | 7 |
| Yeosu | 0 | 47 | **80** | 13 | 7 |
| Daegu | 0 | **60** | 53 | 7 | 0 |
| Mokpo | 0 | 13 | **87** | 27 | 7 |
| Gwangju | 0 | 40 | **73** | 20 | 7 |
| Jeonju | 0 | 13 | **67** | 33 | 7 |
| Daejeon | 0 | 20 | **73** | 33 | 7 |
| Cheongju | 0 | 20 | **67** | 33 | 13 |
| Gangneung | 0 | 13 | **67** | 60 | 13 |
| Suwon | 0 | 0 | 47 | **60** | 27 |
| Seoul | 0 | 13 | **60** | 53 | 13 |
| Chuncheon | 0 | 0 | 27 | **73** | 40 |

## Ask for your dates

```
https://koreaapi.dev/cherry-blossom-2027.json?arrival=2027-04-01&departure=2027-04-07
```

AI agents can call the same thing as a free MCP tool, `korea_cherry_blossom_chance`, at `https://api.koreaapi.dev/mcp`.

## Notes

- Full bloom was not recorded in every city in the first years (38 of 210 city-springs). There the city's average gap was added to the day of the first flowers.
- First flowers: three or more are open on one branch of the official tree. Full bloom: 80% of the tree is open.
- A warm March can bring the flowers about a week early, as in 2021 and 2023. Rain or wind can end them early.
- All dates since 2000 are in [bloom-dates-2000-2026.csv](bloom-dates-2000-2026.csv).

## Sources

Bloom dates: Korea Meteorological Administration, seasonal observations. We took them from a public copy of those records ([song-eunji/jinhae-bloom-forecast](https://github.com/song-eunji/jinhae-bloom-forecast)) and compared the full-bloom dates with a second copy ([GMU cherry blossom competition](https://github.com/GMU-CherryBlossomCompetition/peak-bloom-prediction)): 61 of the 69 shared dates are the same, and the other 8 look like typing errors in the second copy. Gangneung uses the Buk-Gangneung tree from 2009, Chuncheon the Buk-Chuncheon tree from 2017, and Jinhae the Changwon tree. Counts and text: CC BY 4.0, please link to the page above.
