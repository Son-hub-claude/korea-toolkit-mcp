# Korea e-Arrival Card: offline until January 25, 2027

The official site https://www.e-arrivalcard.go.kr is down for maintenance. Its notice gives **December 14, 2026 to January 25, 2027 (Korea time)** and says that the time may change. The first notice said January 6, so many travel sites still show that date.

Until it is back, travellers fill in a **paper arrival card**. They get it on the plane, on the ship or in the arrival hall. It is free.

## Is it working now?

- Page: https://koreaapi.dev/en/korea-arrival-card
- JSON: https://koreaapi.dev/immigration-status.json
- MCP tool (free, no key): `korea_immigration_status` at https://api.koreaapi.dev/mcp

A server opens the front page of the e-Arrival Card, K-ETA, HiKorea and Korea Visa Portal sites every 20 minutes. The page and the JSON change by themselves when a site opens or when the date in the notice moves.

```
curl -s https://koreaapi.dev/immigration-status.json
```

## Who needs a card

| Traveller | Card |
|---|---|
| Enters without a visa and has no K-ETA | Yes |
| Enters with a Korean visa, also with an approved K-ETA | Yes |
| Enters without a visa and has an approved K-ETA | No |
| Holds a Korean residence card | No |
| Has a group e-visa from China, Vietnam, the Philippines or Indonesia, or a group visa from India or Cambodia | No |

People from the 22 countries and regions that can come without K-ETA (until December 31, 2027) need a card if they have no K-ETA. That includes children.

## What goes in each box

Family name, given name, sex, nationality, date of birth (YYYY-MM-DD), occupation, address and phone in Korea, purpose of visit, departure date, flight number (optional), signature. Write in English or Korean. There is no box for a passport number or an e-mail address.

The page shows what to write in each box and saves it as a picture. What people type stays in their browser.

日本語: https://koreaapi.dev/ja/kankoku-nyukoku-card · 繁體中文: https://koreaapi.dev/zh-tw/korea-arrival-card · 简体中文: https://koreaapi.dev/zh/hanguo-rujing-ka · Tiếng Việt: https://koreaapi.dev/vi/to-khai-nhap-canh-han-quoc

## Sources

- Notice on the official site: https://www.e-arrivalcard.go.kr
- Paper card: Enforcement Rules of the Immigration Act, form 1-2 (revised October 29, 2024)
- Who needs a card: https://overseas.mofa.go.kr/au-sydney-en/brd/m_2362/view.do?seq=760806
- K-ETA exemption: https://www.mofa.go.kr/ca-en/brd/m_5231/view.do?seq=761822

Independent project, not a government service. Checked on January 1, 2027.
