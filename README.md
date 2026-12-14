# Voice AI Agents Landscape

**A living, ranked market map of voice AI agents. It finds new players on its own and shows its work.**

Static market maps go stale the week they are published. This repo turns two of them (the Dealroom *Voice AI Agents Landscape* and the SuperBryn *Voice AI in contact centres* map, December 2026) into a dataset that **refreshes itself every week**:

1. **Tracks** every company on both maps, merged into one taxonomy of 29 segments across the infrastructure and application layers.
2. **Discovers** new entrants from the Y Combinator directory, Launch HN, GitHub, and funding headlines, scores how confident it is that each one belongs, and auto-promotes the convincing ones.
3. **Ranks** everyone with a transparent, configurable score built from press momentum, funding, open-source traction, analyst consensus and product evidence.
4. **Reports** what changed: new entrants, rank movers, fresh funding, and which segments are hot and open versus hot and crowded.

**Interactive map:** [cobusgreyling.github.io/voice-ai-landscape](https://cobusgreyling.github.io/voice-ai-landscape/) (served from `/docs` once GitHub Pages is enabled; or just open `docs/index.html` locally). Full tables: [`LANDSCAPE.md`](LANDSCAPE.md). Latest change report: [`reports/LATEST.md`](reports/LATEST.md). Raw data: [`data/exports/companies.csv`](data/exports/companies.csv).

<!-- landscape:stats:start -->
**195 companies** across **29 segments** · 21 flagged hot by analysts · 23 on both source maps · 14 auto-discovered · 43 candidates on the watchlist · $5.2B of funding detected in 24 months · last updated **2026-12-14**
<!-- landscape:stats:end -->

## Leaderboard (top 25)

Score is 0-100 and relative to this universe. Δ is movement in overall rank since the previous run. 🔥 = flagged hot by an analyst map.

<!-- landscape:leaderboard:start -->
| # | Δ | Company | Type | Segments | Score | Tier | Press 30d | Largest round |
|--:|:-:|---|---|---|--:|---|--:|--:|
| 1 | – | [ElevenLabs](https://elevenlabs.io) | Scale-up | Text to speech, Speech recognition +1 | **82.2** | Leader | 21 | $500M |
| 2 | ▲1 | [OpenAI](https://openai.com) | Model lab | Speech-to-speech models, Reasoning models +1 | **77.7** | Leader | 22 | n/a |
| 3 | ▲3 | [Google](https://cloud.google.com) | Big tech | Speech-to-speech models, Reasoning models +1 | **72.9** | Leader | 7 | n/a |
| 4 | – | [xAI](https://x.ai) | Model lab | Speech-to-speech models | **68.7** | Leader | 11 | n/a |
| 5 | ▼3 | [Cohere](https://cohere.com) | Model lab | Reasoning models | **67.4** | Leader | 9 | n/a |
| 6 | ▼1 | [Twilio](https://twilio.com) | Incumbent | Telephony and transport | **67.4** | Leader | 10 | n/a |
| 7 | ▲1 | [Salesforce](https://salesforce.com) | Big tech | Contact centre incumbents | **66.1** | Leader | 7 | n/a |
| 8 | ▼1 | [Microsoft](https://microsoft.com) | Big tech | Contact centre incumbents | **63.9** | Leader | 11 | n/a |
| 9 | – | [Deepgram](https://deepgram.com) | Scale-up | Text to speech, Speech recognition | **57.4** | Leader | 3 | $130M |
| 10 | – | [SoundHound AI](https://soundhound.com) | Incumbent | Enterprise customer service | **55.5** | Leader | 6 | n/a |
| 11 | – | [NVIDIA](https://nvidia.com) | Big tech | Speech recognition | **54.9** | Leader | 4 | n/a |
| 12 | ▲2 | [Anthropic](https://anthropic.com) | Model lab | Reasoning models | **53.4** | Leader | 3 | n/a |
| 13 | ▲5 | [Amazon](https://aws.amazon.com) | Big tech | Speech-to-speech models, Contact centre incumbents | **53.0** | Leader | 2 | n/a |
| 14 | ▼2 | [Zoom](https://zoom.com) | Incumbent | Contact centre incumbents | **52.0** | Leader | 3 | n/a |
| 15 | – | [PolyAI](https://poly.ai) | Scale-up | Enterprise customer service | **51.5** | Leader | 2 | $86M |
| 16 | ▲1 | [Five9](https://five9.com) | Incumbent | Contact centre incumbents | **50.2** | Leader | 2 | n/a |
| 17 | ▼1 | [RingCentral](https://ringcentral.com) | Incumbent | Contact centre incumbents | **49.2** | Leader | 3 | n/a |
| 18 | ▲1 | [LiveKit](https://livekit.io) | Scale-up | Orchestration and runtime, Audio and turn detection | **48.5** | Leader | 0 | $100M |
| 19 | ▲2 | [Sierra](https://sierra.ai) | Scale-up | Enterprise customer service | **47.5** | Leader | 2 | n/a |
| 20 | ▲6 | [Wispr](https://wispr.ai) | Startup | Speech recognition | **47.5** | Contender | 3 | $280M |
| 21 | ▼1 | [Gnani.ai](https://gnani.ai) 🔥 | Startup | India | **47.3** | Contender | 6 | $10M |
| 22 | – | [Genesys](https://genesys.com) | Incumbent | Contact centre incumbents | **47.2** | Contender | 1 | n/a |
| 23 | – | [Assort Health](https://assorthealth.com) | Scale-up | Healthcare front office | **46.3** | Contender | 1 | $120M |
| 24 | – | [Bland](https://bland.ai) | Startup | Orchestration and runtime | **46.2** | Contender | 5 | $50M |
| 25 | ▲27 | [Speechmatics](https://speechmatics.com) | Scale-up | Speech recognition | **46.0** | Contender | 2 | n/a |
<!-- landscape:leaderboard:end -->

### Startups and scale-ups only (top 20)

The overall list is dominated by big tech and model labs because of their press volume and scale. This view ranks only the independent vendors you would compete with, partner with or invest in. The rank column is the **overall** rank.

<!-- landscape:rising:start -->
| # | Δ | Company | Type | Segments | Score | Tier | Press 30d | Largest round |
|--:|:-:|---|---|---|--:|---|--:|--:|
| 1 | – | [ElevenLabs](https://elevenlabs.io) | Scale-up | Text to speech, Speech recognition +1 | **82.2** | Leader | 21 | $500M |
| 9 | – | [Deepgram](https://deepgram.com) | Scale-up | Text to speech, Speech recognition | **57.4** | Leader | 3 | $130M |
| 15 | – | [PolyAI](https://poly.ai) | Scale-up | Enterprise customer service | **51.5** | Leader | 2 | $86M |
| 18 | ▲1 | [LiveKit](https://livekit.io) | Scale-up | Orchestration and runtime, Audio and turn detection | **48.5** | Leader | 0 | $100M |
| 19 | ▲2 | [Sierra](https://sierra.ai) | Scale-up | Enterprise customer service | **47.5** | Leader | 2 | n/a |
| 20 | ▲6 | [Wispr](https://wispr.ai) | Startup | Speech recognition | **47.5** | Contender | 3 | $280M |
| 21 | ▼1 | [Gnani.ai](https://gnani.ai) 🔥 | Startup | India | **47.3** | Contender | 6 | $10M |
| 23 | – | [Assort Health](https://assorthealth.com) | Scale-up | Healthcare front office | **46.3** | Contender | 1 | $120M |
| 24 | – | [Bland](https://bland.ai) | Startup | Orchestration and runtime | **46.2** | Contender | 5 | $50M |
| 25 | ▲27 | [Speechmatics](https://speechmatics.com) | Scale-up | Speech recognition | **46.0** | Contender | 2 | n/a |
| 26 | ▼13 | [Cresta](https://cresta.com) | Scale-up | Enterprise customer service | **45.2** | Contender | 0 | n/a |
| 27 | ▲7 | [Sesame](https://sesame.com) | Startup | Speech-to-speech models | **44.3** | Contender | 2 | $250M |
| 28 | – | [Hyro](https://hyro.ai) | Scale-up | Healthcare front office | **43.8** | Contender | 1 | $45M |
| 29 | – | [Telnyx](https://telnyx.com) | Scale-up | Telephony and transport | **43.7** | Contender | 1 | n/a |
| 30 | ▲2 | [SuperDial](https://superdial.com) 🔥 | Startup | Healthcare revenue cycle | **42.6** | Contender | 3 | $15M |
| 33 | ▲3 | [Inworld](https://inworld.ai) | Startup | Text to speech | **41.2** | Contender | 1 | n/a |
| 34 | ▲5 | [Krisp](https://krisp.ai) 🔥 | Scale-up | Audio and turn detection | **41.1** | Contender | 0 | n/a |
| 37 | ▼12 | [AssemblyAI](https://assemblyai.com) | Scale-up | Speech recognition | **40.5** | Contender | 0 | n/a |
| 38 | ▲2 | [Vapi](https://vapi.ai) | Scale-up | Orchestration and runtime | **40.3** | Contender | 0 | $50M |
| 39 | ▲2 | [Pipecat](https://pipecat.ai) | Open source | Orchestration and runtime, Audio and turn detection | **40.2** | Contender | 0 | n/a |
<!-- landscape:rising:end -->

## What moved

<!-- landscape:movers:start -->
**Climbing:** Upfirst ▲39, Tuner ▲35, Speechmatics ▲27, Sesame ▲7, SquadStack ▲7, Wispr ▲6

**Slipping:** Raven ▼44, Meta ▼20, Coval ▼16, Retell AI ▼15, Cresta ▼13, AssemblyAI ▼12
<!-- landscape:movers:end -->

## Recent funding signals (last 150 days)

Parsed from press headlines (company must be the subject, valuations and "in talks" rumours excluded, duplicates across outlets collapsed). Amounts in other currencies are converted approximately.

<!-- landscape:funding:start -->
| Date | Company | Amount | Round | Segment | Source |
|---|---|--:|---|---|---|
| 2026-12-11 | Blynt ✦ | $6M | – | Horizontal voice agents | [Blynt raises €5.54 million with backing from Arthur Mensch t…](https://news.google.com/rss/articles/CBMi3gFBVV95cUxNOG5HclNjeGJYWVhvTGVzZnVpMkZzb0hRTkNlaXJxTmVYRUlfdTdtcGExT24yclRaR0lFLWV4SWQzaUM3WGtJVjhVZHRSRDFMalJKYnpHcUVmSkV0STRXVW1sRk05WFRma2RkMDhMajZYblYyTlNZLVRLMk1rakt2VllpdlZPejdDYVF1RGh3V0JKeFhoX0R6TkFQSGlHNEViMnBIWnV6UE1jNV9wNG02Y1RFSVZ1Sk4tcEFwLVUyRVR1TFg1ci1UUlNuX196aUlPLTlqS2pVZkFVV0hOLVE?oc=5) |
| 2026-12-09 | Auravoce ✦ | $800K | Seed | Horizontal voice agents | [Auravoce raises $800K seed from Sequoia for small-business v…](https://news.google.com/rss/articles/CBMiogFBVV95cUxQSHM1dGEyMzNJbm1IMEdZZUp0VUgyMXBOdEJXS0l1X3U3WktrVU8xZmxXUUw4LUtqaVlvN0tyZmJod0Nfd2JSQ05XTVRZdm9LNm81MVRDY1RaMHRNWVJTb2FibVFmNDdFcThFRUZ0elRHVl9HT2htWFN3M0tTZDR2ZmJmUjNqS3NWcVFBb2RzNE1RRWI0UUtNancwR2ZNVmdDdWc?oc=5) |
| 2026-12-07 | Tuner | $1.5M | Pre-Seed | Horizontal voice agents | [Tuner raises $1.5M pre-seed to test voice AI agents](https://news.google.com/rss/articles/CBMijAFBVV95cUxNN3phM3N3OW9iTmNhWHJ6RjJGMVVZcjc2TUJTOC1pUHUtOFB3bkZvWDZGTUktY19xUHBsQThoYnNMRFdxa0VjeTlWUnBoRm1VZmZRNjFLd193U0ZkcHRwZUZYQWlGMDVsZ1NrWjNVLXRoczZocHoxUzhZT3NmSFNmaVRXR2tZaWM0aUg4cw?oc=5) |
| 2026-12-04 | Dextr AI | $6.7M | – | Legal, travel and hospitality | [Dextr AI Raises $6.7M, Expands to 250 Properties](https://news.google.com/rss/articles/CBMiekFVX3lxTFBnTUlMd3Y2LVdvUjVpdXlaRm5uQkRHcTlpZTF6MVNZbzZveXl0OXlOckxtTDdSY3BIa3VGS01SNXBzcklGTGN6ZHVoT2t0WkdxTzg2S05OVlFHalNGWWJwbjJLd1B3SFIxbWR1YnBRTFdEbVlKcEdGXzJn?oc=5) |
| 2026-11-25 | Elbic | $3M | – | Horizontal voice agents | [YC-backed Elbic raises $3M to keep AI phone calls off US ser…](https://news.google.com/rss/articles/CBMif0FVX3lxTE1yYWR6dnVPRl9ldi04U1Q1Z3I2ZG9fbFNoZ09RQ1lOTy1sTlh3OThyVkU3OVE3dVh5a3U1WWVteU43bnRtZ0RCaGJEWVNYYnlURDdhYW1aQ0VmdWJYWmdYdzFpeUhGOEJEOEdRaGxFYXJXQ3d1b0xzTldFckpudWc?oc=5) |
| 2026-11-25 | Permut ✦ | $3.2M | – | Horizontal voice agents | [Permut raises €3M to turn conversational AI into a revenue d…](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNejMtNEx6ZmhQc2Nyb1BpRHJLU0phYWM3M0xGS2VRUFlCLUg1UXhiN2NuMmVCaDg1ZFkwQnh2V0dBcWVqTmhoVHZhcEFyVFlVTFFBTE10c2JRWlU0RFVic0N6LWs3ZUVpZFA2a3dFY3BWWnUxejhPT0xmQ3d0WEtSR2pYNnpBeUVudE9ZeFZCOWNoUmVKT1pBblJxb04tQnFIaUFFSXZ3SDNJQQ?oc=5) |
| 2026-11-11 | Helix ✦ | $6.2M | Pre-Seed |  | [Helix Raises $6.2M Pre-Seed for On-Device Voice Verification](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQNnVSRFgybkpYb3prWG9USU5ZMlRqNTk3VURwd3R4WUwtWDlrbXU2NEdHcE9GYl82eUpYb1VEcHhndGtLajNDWGpfNUU5SFRkSURnTVFvVDNiSFdCVWdjNDczZXhOM1VKel93cy0tMHphSkZjc05yaFBOc0FCQVV2LTE4c3pRdHJs?oc=5) |
| 2026-11-04 | KrosAI ✦ | $135K | – | Horizontal voice agents | [KrosAI Raises USD 135 K To Expand AI Voice Infrastructure Ac…](https://news.google.com/rss/articles/CBMijAFBVV95cUxNeGt1bEdIS1U1TUN2SnBuQ3hkajVoUjBiamdyYV9iOEdFZHZHZmxzdzczRkRid2xieU9od2x3U0lsTWtLaU1vUHFjUmRzUkpsbE55S0ZXNURoT0NhVjljZlVYVHhHa1NFeFFOX0FBYTVrSHdGOWtIdUtxWGgyckJhTVJhQ2twR29CVFFIUA?oc=5) |
| 2026-11-03 | Guava ✦ | $12.5M | – | Horizontal voice agents | [Exclusive: AI voice startup Guava raises $12.5M](https://news.google.com/rss/articles/CBMilgFBVV95cUxPaFlkYmY5NnZ3ZHFvMHdxem0wS1lYSzA1eWY2Y3J1VENlRGtURnRnc0VqQU1VSUtmaHBpdnlaQ1NBNk1tSHd4ak9jcEw0NzU3XzM3SkRnbm5hOHp0RVpxcHpyUWFxN3dNRnFfS2dELUVKQTV1SXBQbGxtTlZVc1F2WlJWd3VkRHdOZkJOQnpZSjF2eW1sLVE?oc=5) |
| 2026-10-26 | Hunar.AI ✦ | $4.8M | – | Horizontal voice agents | [Hunar.AI raises Rs 40 Cr in funding to expand conversational…](https://news.google.com/rss/articles/CBMi8AFBVV95cUxOTHZSV2N2V09XNE1FdmIyUV9ockloaUxpSG1yWG5INUJjaFljYTJ4OEYyV0hONTRPNGhrSVNYdjI3TW85dFVFdTV4Ni14bUtvcmRRQ0lqRUxyTzNSbTFEUzlhaHoxMUYtd0dlMUlUN3l1QjJBR01PeElFN2habmlkZ3VDT3JrWWwtOG12V1VVOUtLTk85RG5PNXp3LWFzcnpHczhidkxZUXdYaDhWQ3VlZ1YzQ1kwZFIyREZHLVJDenFwQTBfWTFRZU1zOEVjMFh1NDFWYlh6Rnd1S0FLU1d1clhFX1JfVTVjZmFpaDRJR3g?oc=5) |
| 2026-10-22 | Karta AI ✦ | $3M | – | Orchestration and runtime | [Karta AI raises $3 million for voice AI platform targeting b…](https://news.google.com/rss/articles/CBMijgFBVV95cUxPRDdMRXdub1h4dzEzN3JKZEV2YWRFdWtXMjVFY0p1Y2hnT0RCeWZSTlhnYUc1ZkV3X09DeFRMLUotSzRTU2Y2T2JKeW1xV2JyTDMycjU5RFpFSEdjbWZRdWFIak9JdnBsbV9IVXNTZXc5dDNlMndVdnItVDRvMVpPdk5BcWJENGRGdjFteldB0gGTAUFVX3lxTE0tMWlLN1ZqbnNNNVBPcnV0QmFQV0ZiRDNueVNMZm16VVI4MG5jMjB1T3h2WnpGU2ZzXzhTNDZoTF9NRHJoVmxuS3IwaV9CSEV4VDQzcTVMYzJwWDFkN1I2NGZVT045X3AtRDZnbC1kLXY2VjB1LTJOZWszSm1Ed1VYajY0V2NCUWg4YjF3RnY2WVViUQ?oc=5) |
| 2026-10-02 | Murf AI ✦ | $10M | Series A |  | [Synthetic Speech Startup Murf AI Raises $10M in Series A](https://news.google.com/rss/articles/CBMiqAFBVV95cUxPaXNIOGM2cjBZVndCSEVoQWh1NVFGX2hLQWFqRmUtWUxKc2oyY0V4Wm5JbU9tN1g5eHR0VDVrWnJKTWlIdjdCVGdyc283U3pMLTlud1JBbGlKb1ZBT2owR00wYkZITllvQWVDRXJyal9MTXRoQXZGcVkycllfd0xBM0xCakhKZS1xeEdjeXhPNndSbmdHOWxJdzdWS0tuY0hhTVRmWC1fdTc?oc=5) |
| 2026-10-01 | Deepslate ✦ | $8.8M | seed | Orchestration and runtime | [Deepslate raises $8.8M seed to build a speech-to-speech AI m…](https://news.google.com/rss/articles/CBMipAFBVV95cUxNTnh1WUhwN1NWVmFWaWU1SXhuLWRwckdFUG1SS1JlODF6NkZZVGEzRVpHX3FRQVZUVjVUQ0ZfTDVvaFFrS1Y4Mm5wTE5qd0RCRE41a2puaS1ZOERHNjZIMld5QXJVbHZFQ1hYM21oWGNzVTJKcjlPSkFfanhfOVg2Mnl0dkhfQUw4U1RtNHFienYzOHBkS1d1TVZ6YVlVa3QycFg2OA?oc=5) |
| 2026-09-29 | Elise AI | $350M | – | Real estate and property | [a16z-backed EliseAI raises $350M, doubles valuation to $4B](https://news.google.com/rss/articles/CBMilAFBVV95cUxOR1dqWUt2eEExUUlhRmJYYmdZeWtQWFE0SEpuZHgxWDRRMF9Wa0F0N3NodGxQR0RyN25fX1U5RUZxSFEwa1pvcFBjVlhwbThkY2haNnAyQlYzdGZNdHRNNjlKb3F6Smx6S2IwRUVzRUdnbThQMW9PeVFyUGRUR2R4ak53emVzc3FjOUVrenhrNXp0OUhu?oc=5) |
| 2026-09-28 | Modulate | $25M | – | Horizontal voice agents | [Modulate raises $25M for its voice models and analysis suite](https://news.google.com/rss/articles/CBMimgFBVV95cUxOV05rUkdoRkJsanlaRGN6aVJHVGdBOGZ3NzJuM1JWYktNb1pubFA0RDk4TDliSWFwMVBVZ21ZaFVGU3dxVnczb2FZdzBrSW51M0hXVXYtdE1GT0hVRXlpM1VzYkthaTVmTThMLTZWeUNoRUZESzFmdG5FRTFFRmt5eUxGcTZsZk1QcXFaUmRqbUFwVlVCbWU4bzhR?oc=5) |

✦ = not yet on the main ranking (watchlist).
<!-- landscape:funding:end -->

## Where the market is heating up

*Heat* blends 30-day press volume with funding detected over 24 months. **Hot and open** segments have momentum without a crowd; **hot and crowded** is where funded rivals and incumbents collide.

<!-- landscape:segments:start -->
| Segment | Layer | Cos. | 🔥 | Press 30d | Funding detected (24m) | Heat | Position | Current leaders |
|---|---|--:|--:|--:|--:|--:|---|---|
| Speech recognition | Infrastructure | 7 | 0 | 55 | $965M | 100 | Hot and crowded | ElevenLabs, OpenAI, Deepgram |
| Enterprise customer service | Application | 22 | 0 | 33 | $913M | 85 | Hot and crowded | ElevenLabs, SoundHound AI, PolyAI |
| Speech-to-speech models | Infrastructure | 6 | 0 | 44 | $500M | 82 | Hot and open | OpenAI, Google, xAI |
| Text to speech | Infrastructure | 6 | 1 | 25 | $654M | 73 | Hot and open | ElevenLabs, Deepgram, Inworld |
| Reasoning models | Infrastructure | 6 | 0 | 42 | n/a | 52 | Hot and open | OpenAI, Google, Cohere |
| Contact centre incumbents | Application | 17 | 0 | 39 | n/a | 50 | Hot and crowded | Google, Salesforce, Microsoft |
| Orchestration and runtime | Infrastructure | 7 | 1 | 5 | $279M | 40 | Hot and crowded | LiveKit, Bland, Vapi |
| Real estate and property | Application | 6 | 0 | 1 | $600M | 40 | Hot and open | Elise AI, Upfirst, Entrata |
| Healthcare front office | Application | 9 | 1 | 3 | $343M | 38 | Hot and crowded | Assort Health, Hyro, Notable |
| India | Application | 6 | 1 | 8 | $10M | 27 | Hot and open | Gnani.ai, Yellow.ai, SquadStack |
| Telephony and transport | Infrastructure | 6 | 0 | 11 | n/a | 27 | Hot and open | Twilio, Telnyx, Vonage |
| Horizontal voice agents | Application | 10 | 0 | 4 | $50.5M | 25 | Hot and crowded | Modulate, Elbic, Tuner |
| Healthcare revenue cycle | Application | 6 | 1 | 4 | $15M | 21 | Hot and open | SuperDial, Outbound AI, Infinitus |
| Legal, travel and hospitality | Application | 11 | 1 | 1 | $96.9M | 21 | Hot and crowded | Canary Technologies, Upfirst, RateGain |
| Logistics and fleet | Application | 3 | 1 | 0 | $252M | 20 | Hot and open | HappyRobot, FleetWorks, LoadPartner |
| Recruiting and screening | Application | 6 | 2 | 0 | $135M | 15 | Quiet | HeyMilo, micro1, Apriora |
| Patient outreach | Application | 4 | 0 | 0 | $126M | 14 | Quiet | Hippocratic AI, careCycle, OMI |
| Home services and front desk | Application | 7 | 2 | 0 | $125M | 14 | Mature and crowded | Avoca, Rosie, Sameday AI |
| Audio and turn detection | Infrastructure | 5 | 1 | 0 | $100M | 13 | Quiet | LiveKit, Krisp, Pipecat |
| Ambient documentation | Application | 5 | 0 | 1 | n/a | 8 | Quiet | Suki, Corti, Nabla |
| Banking and credit unions | Application | 5 | 0 | 1 | n/a | 8 | Quiet | Glia, Eltropy, Backbase |
| Restaurants and QSR | Application | 6 | 1 | 0 | $39.5M | 8 | Quiet | Loman.ai, Slang.ai, SYNQ3 |
| Evaluation and observability | Infrastructure | 6 | 1 | 0 | $30.4M | 7 | Quiet | Coval, Cekura, Maxim AI |
| Government and emergency | Application | 5 | 1 | 0 | $14M | 5 | Quiet | Prepared, Aurelian, Code Four |
| Insurance | Application | 8 | 3 | 0 | n/a | 0 | Mature and crowded | Liberate, Sonant AI, Strada |
| Financial services and collections | Application | 8 | 1 | 0 | n/a | 0 | Mature and crowded | Floatbot, Skit.ai, Domu |
| Sales and enablement | Application | 6 | 1 | 0 | n/a | 0 | Quiet | Alta, CallHippo, 11x |
| Auto dealerships | Application | 6 | 2 | 0 | n/a | 0 | Quiet | Brooke.ai, Numa, Dealer PAM |
| Retail and e-commerce | Application | 5 | 0 | 0 | n/a | 0 | Quiet | Gladly, Kustomer, Consio |
<!-- landscape:segments:end -->

## Watchlist: new players the engine found

Not yet on the main ranking. Confidence combines voice relevance, number of independent sources and a website check. At 0.70+ with a verified site and a classifiable segment, a candidate is promoted automatically.

<!-- landscape:watchlist:start -->
| Candidate | Likely segment | Confidence | Evidence | Latest evidence |
|---|---|--:|---|---|
| [Blynt](https://blynt.ai) | Horizontal voice agents | 0.69 | funding | [EU-Startups: Blynt raises €5.54 million with backing from Arthur Mensch to help companies](https://news.google.com/rss/articles/CBMi3gFBVV95cUxNOG5HclNjeGJYWVhvTGVzZnVpMkZzb0hRTkNlaXJxTmVYRUlfdTdtcGExT24yclRaR0lFLWV4SWQzaUM3WGtJVjhVZHRSRDFMalJKYnpHcUVmSkV0STRXVW1sRk05WFRma2RkMDhMajZYblYyTlNZLVRLMk1rakt2VllpdlZPejdDYVF1RGh3V0JKeFhoX0R6TkFQSGlHNEViMnBIWnV6UE1jNV9wNG02Y1RFSVZ1Sk4tcEFwLVUyRVR1TFg1ci1UUlNuX196aUlPLTlqS2pVZkFVV0hOLVE?oc=5) |
| [Presto](https://presto.com) | Horizontal voice agents | 0.69 | funding | [Yahoo Finance: Presto Raises $10 Million to Accelerate Voice AI Leadership](https://news.google.com/rss/articles/CBMioAFBVV95cUxOdmxSUEcyLUF2eW01QmVnTW15aUdiNm4tM1pLanYzZDdMVmxDSDFueFR4NzhzQU1tNUtkaFdYLTBpT0hHc1A5QjVMWmZYUVRXbmpPZHBpa3pMU0owQ1hrUDBXaTRJSDR6N29ramNsaGg0d3VPR1hBVWwzSTB3RmdmUmk3TlpKZVo2eURNcjVsT2Q1MHV0am9hbTFQcUN6WlRq?oc=5) |
| [rapidaai](https://rapida.ai) | Horizontal voice agents | 0.67 | github | [768 stars on voice-ai](https://github.com/rapidaai/voice-ai) |
| [Auravoce](https://auravoce.com) | Horizontal voice agents | 0.69 | funding | [Dealroom: Auravoce raises $800K seed from Sequoia for small-business voice AI](https://news.google.com/rss/articles/CBMiogFBVV95cUxQSHM1dGEyMzNJbm1IMEdZZUp0VUgyMXBOdEJXS0l1X3U3WktrVU8xZmxXUUw4LUtqaVlvN0tyZmJod0Nfd2JSQ05XTVRZdm9LNm81MVRDY1RaMHRNWVJTb2FibVFmNDdFcThFRUZ0elRHVl9HT2htWFN3M0tTZDR2ZmJmUjNqS3NWcVFBb2RzNE1RRWI0UUtNancwR2ZNVmdDdWc?oc=5) |
| [Karta AI](https://getkarta.ai) | Orchestration and runtime | 0.69 | funding | [Elets BFSI: Karta AI Raises $3 Million Seed Round Led by PeerCapital and Cedar Hill Capita](https://news.google.com/rss/articles/CBMiggFBVV95cUxQaEFxeTlBemwtZVdmdWVVUnNubllxcUx5b1FHclFBVmNMZWY0QkF3Y0JaTzQtdDhzSEE1Qk00VDBCMWtKM1d3Yks5LVdyRk9ydVVFV3BPNlRsZTBiaDFXd0JWWUNLTjB1WEdGeUVEOEFjYW9RektBY0liQXRaamwzRGJn?oc=5) |
| [Navana.ai](https://navana.ai) | Orchestration and runtime | 0.69 | funding | [Elets BFSI: Navana.ai Raises ₹40 Crore in Series A to Scale Voice AI for BFSI](https://news.google.com/rss/articles/CBMipgFBVV95cUxNeGtEck5DU3kzS1RtM0pCamxuTmI5NXd2S2dLQi03Tzl1Y2hJeTY0Q3d0OGRCc2pSRUtwMS1lVllMTmxQN1M1VkIwUkotcC1HbmtqZ0VDeVhlcGlfSlRqSE43eWVtV2kxbnFlU1dqUHJmZVVPWTBKcWN4cWJ4NzJ3UHg5djVUbU9qcUpvYzljdnJ3Y2szcUZzYXZLeThsWUE4NkU5anV3?oc=5) |
| [fluxions-ai](https://fluxions.ai/blog/vui-launch) | Text to speech | 0.67 | github | [793 stars on vui](https://github.com/fluxions-ai/vui) |
| [izwi-ai](https://docs.izwiai.com/) | Text to speech | 0.67 | github | [512 stars on izwi](https://github.com/izwi-ai/izwi) |
| [Permut](https://permut.ai) | Horizontal voice agents | 0.69 | funding | [Tech.eu: Permut raises €3M to turn conversational AI into a revenue driver for brands](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNejMtNEx6ZmhQc2Nyb1BpRHJLU0phYWM3M0xGS2VRUFlCLUg1UXhiN2NuMmVCaDg1ZFkwQnh2V0dBcWVqTmhoVHZhcEFyVFlVTFFBTE10c2JRWlU0RFVic0N6LWs3ZUVpZFA2a3dFY3BWWnUxejhPT0xmQ3d0WEtSR2pYNnpBeUVudE9ZeFZCOWNoUmVKT1pBblJxb04tQnFIaUFFSXZ3SDNJQQ?oc=5) |
| Guava | Horizontal voice agents | 0.65 | funding | [The American Bazaar: Guava secures $12.5 million seed funding to scale its AI voice agent](https://news.google.com/rss/articles/CBMisgFBVV95cUxOcld6M1NXRjlhUTBicnVhZU1OeVJTNEJIV1JDR2FLUWRCN3N6R0tfc2RfVklKQmUwUHhwOVlmX2ZHX2VNdms0SWRobG5zcnkxenlTbWFHZHVzVW9BTXJpMGd4eVdONUdBdnJ1Z1R0b21Ra2Iwb1dBQkRRN1Q2MmJoXzFxOUY4WEtCNFdPSjZfUjRlS0ZKUmNrbUdyOHR2eUlzMEdUczJlMGFiTE1DTklvVE53?oc=5) |
| [KrosAI](https://krosai.com) | Horizontal voice agents | 0.69 | funding | [WeeTracker: KrosAI Raises USD 135 K To Expand AI Voice Infrastructure Across Africa](https://news.google.com/rss/articles/CBMijAFBVV95cUxNeGt1bEdIS1U1TUN2SnBuQ3hkajVoUjBiamdyYV9iOEdFZHZHZmxzdzczRkRid2xieU9od2x3U0lsTWtLaU1vUHFjUmRzUkpsbE55S0ZXNURoT0NhVjljZlVYVHhHa1NFeFFOX0FBYTVrSHdGOWtIdUtxWGgyckJhTVJhQ2twR29CVFFIUA?oc=5) |
| [Tellia](https://tellia.com) | Horizontal voice agents | 0.69 | funding | [EU-Startups: French AgTech startup Tellia raises €4.3 million to scale voice-enabled data](https://news.google.com/rss/articles/CBMivgFBVV95cUxQODY5cFBQLWNHZENURldzSlF2cUoyN1luM01fR3UxcllfbWVNX2pnWHZoSElIZWJPQWQxYkN1QjJXWWtSamNmb292V19URk9ya3dFZGkxQ3dUMU9iLUZub1Vvd2ZUUHBjWnBfSTNLMlZnWnNuVWVvT3AwTmNoMzRVVVotUDdPaWNYSHhQTmVRNVZheDJ0MUVGVzg1MWpJTHFUaGNleHRQNHZUU2h6TmFwbEgtT3RVRWx4RkZLZkN3?oc=5) |
| [Hunar.AI](https://hunar.ai) | Horizontal voice agents | 0.69 | funding | [People Matters - HR News: Hunar.AI raises Rs 40 Cr in funding to expand conversational AI](https://news.google.com/rss/articles/CBMi8AFBVV95cUxOTHZSV2N2V09XNE1FdmIyUV9ockloaUxpSG1yWG5INUJjaFljYTJ4OEYyV0hONTRPNGhrSVNYdjI3TW85dFVFdTV4Ni14bUtvcmRRQ0lqRUxyTzNSbTFEUzlhaHoxMUYtd0dlMUlUN3l1QjJBR01PeElFN2habmlkZ3VDT3JrWWwtOG12V1VVOUtLTk85RG5PNXp3LWFzcnpHczhidkxZUXdYaDhWQ3VlZ1YzQ1kwZFIyREZHLVJDenFwQTBfWTFRZU1zOEVjMFh1NDFWYlh6Rnd1S0FLU1d1clhFX1JfVTVjZmFpaDRJR3g?oc=5) |
| [Hellobot](https://hellobot.com) | Horizontal voice agents | 0.69 | funding | [Dealroom: Hellobot raises $1.3M, moves HQ to Wrocław to scale voice AI](https://news.google.com/rss/articles/CBMilwFBVV95cUxOZWZVbFdYaVN4OU5kdWtaR2R6b2xGdTlNZ0Ffc0xVVUg5MDFrSWYwMU5JN2wxdUl4cEJMT1RSX25rUld0ZkhvYWlTV2RXVVliSmJXZkZJaUF4WVphbkpyQ3I4aDFvTHI2UGEzTkdVSWFiNG1fc084azduV2ZvbkFIUlVwZEJzTnVwcExvY0k1T2o3OXRVdWZn?oc=5) |
| [bolna-ai](https://www.bolna.ai) | Horizontal voice agents | 0.61 | github | [852 stars on bolna](https://github.com/bolna-ai/bolna) |
<!-- landscape:watchlist:end -->

## How the stack fits together

```mermaid
flowchart TB
  subgraph App[Application layer: who owns the customer]
    V[Vertical agents: healthcare, insurance, auto, real estate, logistics, gov ...]
    H[Horizontal agents: customer service, sales, recruiting, home services]
    C[Platforms: Genesys, Five9, NiCE, Talkdesk, Zoom, RingCentral ...]
  end
  subgraph Infra[Infrastructure layer: picks and shovels]
    O[Orchestration and runtime]
    M[Speech-to-speech and reasoning models]
    S[STT / TTS / turn detection]
    T[Telephony and transport]
    E[Evaluation and observability]
  end
  V --> O
  H --> O
  C --> O
  O --> M
  O --> S
  O --> T
  E -.tests.-> O
```

## Using it for strategy

| If you are... | Start with |
|---|---|
| **Choosing where to build** | Segment table above. Look for *Hot and open* segments, then read the leaders in [`LANDSCAPE.md`](LANDSCAPE.md) to see whether the incumbents are startups, scale-ups or platforms. |
| **Choosing vendors** | Filter the interactive map by layer. Infrastructure segments list the credible alternatives with press, GitHub and funding evidence behind each score. |
| **Investing or tracking competitors** | The watchlist and `reports/` show new entrants and funding headlines the week they appear. Diff `data/history/*.json` for rank trajectories. |
| **Positioning a product** | Check `maps` and `segments` per company: firms on both source maps or spanning several segments are the horizontal threats. |

## Run it yourself

```bash
pip install -r requirements.txt
python -m landscape update            # discover + enrich + score + re-render (about 10-15 minutes)
python -m landscape update --no-discover --only vapi,retell-ai     # quick refresh of a few companies
python -m landscape score             # re-score and re-render from stored signals (offline, seconds)
python -m landscape candidates        # see the discovery queue
python -m landscape promote <id> --segment <segment>   # accept a candidate
python -m landscape reject <id> --reason "not voice"   # never propose it again
python -m landscape add "Acme Voice" --segment home-services --website https://acme.example --kind startup
python -m landscape validate          # data integrity checks (run in CI)
python -m landscape update --max-age-hours 20   # resume: skip anything fetched recently
make help                             # test, lint, serve and other shortcuts
```

No API keys are needed. Set `GITHUB_TOKEN` to lift GitHub rate limits (the Actions workflow does this automatically). Everything is plain YAML/JSON in [`data/`](data/); the only dependency is PyYAML.

## Keeping it fresh

[`.github/workflows/update.yml`](.github/workflows/update.yml) runs every Monday, executes `python -m landscape update`, and commits the refreshed README, `LANDSCAPE.md`, site data, signals, history snapshot and report straight to `main`. Trigger it manually from the Actions tab at any time.

## Contributing

The most valuable contributions are corrections: a missing website, a wrong segment, a company that should exist. See [CONTRIBUTING.md](CONTRIBUTING.md). Scoring is documented in [docs/METHODOLOGY.md](docs/METHODOLOGY.md), including what it cannot see, and every data file in [docs/DATA_SCHEMA.md](docs/DATA_SCHEMA.md).

## Sources and credit

Seed lists transcribed from the Dealroom *Voice AI Agents Landscape* (a sample of its 301-company map) and the SuperBryn *Voice AI in contact centres* map (December 2026, 67 providers). Live signals come from Google News RSS, Hacker News (Algolia), the GitHub API, the community-maintained [YC directory mirror](https://github.com/yc-oss/api) and company websites. All trademarks belong to their owners. This is a research aid, not investment advice.

MIT licensed.
