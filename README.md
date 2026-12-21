# Voice AI Agents Landscape

**A living, ranked market map of voice AI agents. It finds new players on its own and shows its work.**

Static market maps go stale the week they are published. This repo turns two of them (the Dealroom *Voice AI Agents Landscape* and the SuperBryn *Voice AI in contact centres* map, December 2026) into a dataset that **refreshes itself every week**:

1. **Tracks** every company on both maps, merged into one taxonomy of 29 segments across the infrastructure and application layers.
2. **Discovers** new entrants from the Y Combinator directory, Launch HN, GitHub, and funding headlines, scores how confident it is that each one belongs, and auto-promotes the convincing ones.
3. **Ranks** everyone with a transparent, configurable score built from press momentum, funding, open-source traction, analyst consensus and product evidence.
4. **Reports** what changed: new entrants, rank movers, fresh funding, and which segments are hot and open versus hot and crowded.

**Interactive map:** [cobusgreyling.github.io/voice-ai-landscape](https://cobusgreyling.github.io/voice-ai-landscape/) (served from `/docs` once GitHub Pages is enabled; or just open `docs/index.html` locally). Full tables: [`LANDSCAPE.md`](LANDSCAPE.md). Latest change report: [`reports/LATEST.md`](reports/LATEST.md). Raw data: [`data/exports/companies.csv`](data/exports/companies.csv).

<!-- landscape:stats:start -->
**197 companies** across **29 segments** · 21 flagged hot by analysts · 23 on both source maps · 16 auto-discovered · 45 candidates on the watchlist · $5.9B of funding detected in 24 months · last updated **2026-12-21**
<!-- landscape:stats:end -->

## Leaderboard (top 25)

Score is 0-100 and relative to this universe. Δ is movement in overall rank since the previous run. 🔥 = flagged hot by an analyst map.

<!-- landscape:leaderboard:start -->
| # | Δ | Company | Type | Segments | Score | Tier | Press 30d | Largest round |
|--:|:-:|---|---|---|--:|---|--:|--:|
| 1 | ▲2 | [Google](https://cloud.google.com) | Big tech | Speech-to-speech models, Reasoning models +1 | **89.8** | Leader | 32 | n/a |
| 2 | – | [OpenAI](https://openai.com) | Model lab | Speech-to-speech models, Reasoning models +1 | **80.7** | Leader | 38 | n/a |
| 3 | ▼2 | [ElevenLabs](https://elevenlabs.io) | Scale-up | Text to speech, Speech recognition +1 | **78.8** | Leader | 11 | $500M |
| 4 | – | [xAI](https://x.ai) | Model lab | Speech-to-speech models | **73.0** | Leader | 21 | n/a |
| 5 | – | [Cohere](https://cohere.com) | Model lab | Reasoning models | **72.9** | Leader | 17 | n/a |
| 6 | ▲6 | [Anthropic](https://anthropic.com) | Model lab | Reasoning models | **71.0** | Leader | 26 | n/a |
| 7 | ▲1 | [Microsoft](https://microsoft.com) | Big tech | Contact centre incumbents | **67.2** | Leader | 16 | n/a |
| 8 | ▼1 | [Salesforce](https://salesforce.com) | Big tech | Contact centre incumbents | **60.9** | Leader | 6 | n/a |
| 9 | ▼3 | [Twilio](https://twilio.com) | Incumbent | Telephony and transport | **60.0** | Leader | 3 | n/a |
| 10 | ▲1 | [NVIDIA](https://nvidia.com) | Big tech | Speech recognition | **56.3** | Leader | 5 | n/a |
| 11 | ▲4 | [PolyAI](https://poly.ai) | Scale-up | Enterprise customer service | **55.8** | Leader | 4 | $86M |
| 12 | ▼3 | [Deepgram](https://deepgram.com) | Scale-up | Text to speech, Speech recognition | **53.9** | Leader | 1 | $130M |
| 13 | ▲1 | [Zoom](https://zoom.com) | Incumbent | Contact centre incumbents | **53.9** | Leader | 4 | n/a |
| 14 | ▼4 | [SoundHound AI](https://soundhound.com) | Incumbent | Enterprise customer service | **53.8** | Leader | 5 | n/a |
| 15 | ▲2 | [RingCentral](https://ringcentral.com) | Incumbent | Contact centre incumbents | **53.3** | Leader | 5 | n/a |
| 16 | ▲3 | [Sierra](https://sierra.ai) | Scale-up | Enterprise customer service | **50.8** | Leader | 3 | n/a |
| 17 | ▲14 | [Mistral AI](https://mistral.ai) | Model lab | Reasoning models | **50.4** | Leader | 2 | n/a |
| 18 | – | [LiveKit](https://livekit.io) | Scale-up | Orchestration and runtime, Audio and turn detection | **48.8** | Leader | 0 | $100M |
| 19 | ▲1 | [Wispr](https://wispr.ai) | Startup | Speech recognition | **48.2** | Leader | 3 | $280M |
| 20 | ▼4 | [Five9](https://five9.com) | Incumbent | Contact centre incumbents | **46.5** | Contender | 1 | n/a |
| 21 | ▲2 | [Assort Health](https://assorthealth.com) | Scale-up | Healthcare front office | **46.3** | Contender | 1 | $120M |
| 22 | ▲5 | [Sesame](https://sesame.com) | Startup | Speech-to-speech models | **46.2** | Contender | 3 | $250M |
| 23 | ▲21 | [Talkdesk](https://talkdesk.com) | Incumbent | Contact centre incumbents | **46.0** | Contender | 1 | n/a |
| 24 | ▲54 | [Meta](https://about.meta.com) | Big tech | Reasoning models | **45.7** | Contender | 10 | n/a |
| 25 | ▲4 | [Telnyx](https://telnyx.com) | Scale-up | Telephony and transport | **44.9** | Contender | 1 | n/a |
<!-- landscape:leaderboard:end -->

### Startups and scale-ups only (top 20)

The overall list is dominated by big tech and model labs because of their press volume and scale. This view ranks only the independent vendors you would compete with, partner with or invest in. The rank column is the **overall** rank.

<!-- landscape:rising:start -->
| # | Δ | Company | Type | Segments | Score | Tier | Press 30d | Largest round |
|--:|:-:|---|---|---|--:|---|--:|--:|
| 3 | ▼2 | [ElevenLabs](https://elevenlabs.io) | Scale-up | Text to speech, Speech recognition +1 | **78.8** | Leader | 11 | $500M |
| 11 | ▲4 | [PolyAI](https://poly.ai) | Scale-up | Enterprise customer service | **55.8** | Leader | 4 | $86M |
| 12 | ▼3 | [Deepgram](https://deepgram.com) | Scale-up | Text to speech, Speech recognition | **53.9** | Leader | 1 | $130M |
| 16 | ▲3 | [Sierra](https://sierra.ai) | Scale-up | Enterprise customer service | **50.8** | Leader | 3 | n/a |
| 18 | – | [LiveKit](https://livekit.io) | Scale-up | Orchestration and runtime, Audio and turn detection | **48.8** | Leader | 0 | $100M |
| 19 | ▲1 | [Wispr](https://wispr.ai) | Startup | Speech recognition | **48.2** | Leader | 3 | $280M |
| 21 | ▲2 | [Assort Health](https://assorthealth.com) | Scale-up | Healthcare front office | **46.3** | Contender | 1 | $120M |
| 22 | ▲5 | [Sesame](https://sesame.com) | Startup | Speech-to-speech models | **46.2** | Contender | 3 | $250M |
| 25 | ▲4 | [Telnyx](https://telnyx.com) | Scale-up | Telephony and transport | **44.9** | Contender | 1 | n/a |
| 26 | ▼5 | [Gnani.ai](https://gnani.ai) 🔥 | Startup | India | **44.8** | Contender | 3 | $10M |
| 28 | ▲27 | [Parloa](https://parloa.com) | Scale-up | Enterprise customer service | **44.6** | Contender | 0 | $350M |
| 29 | ▼3 | [Cresta](https://cresta.com) | Scale-up | Enterprise customer service | **44.4** | Contender | 0 | n/a |
| 31 | ▲9 | [Rime](https://rime.ai) 🔥 | Startup | Text to speech | **43.2** | Contender | 1 | $24M |
| 32 | ▼7 | [Speechmatics](https://speechmatics.com) | Scale-up | Speech recognition | **42.5** | Contender | 1 | n/a |
| 35 | ▼2 | [Inworld](https://inworld.ai) | Startup | Text to speech | **41.2** | Contender | 1 | n/a |
| 37 | – | [AssemblyAI](https://assemblyai.com) | Scale-up | Speech recognition | **40.5** | Contender | 0 | n/a |
| 38 | ▼4 | [Krisp](https://krisp.ai) 🔥 | Scale-up | Audio and turn detection | **40.5** | Contender | 0 | n/a |
| 39 | – | [Pipecat](https://pipecat.ai) | Open source | Orchestration and runtime, Audio and turn detection | **40.5** | Contender | 0 | n/a |
| 40 | ▼2 | [Vapi](https://vapi.ai) | Scale-up | Orchestration and runtime | **40.3** | Contender | 0 | $50M |
| 41 | ▼11 | [SuperDial](https://superdial.com) 🔥 | Startup | Healthcare revenue cycle | **40.2** | Contender | 1 | $38.5M |
<!-- landscape:rising:end -->

## What moved

<!-- landscape:movers:start -->
**New to the ranking:** Karta AI (#112), Tellia (#124)

**Climbing:** ServiceNow ▲96, Ambience ▲66, Meta ▲54, Dextr AI ▲52, Vogent ▲46, DeepMark ▲46

**Slipping:** Intercom ▼49, Outbound AI ▼48, Cisco Webex ▼36, Suki ▼27, 3CLogic ▼25, Bland ▼19

**New funding signals:** SuperDial $38.5M; HappyRobot $6.2M; Stella Automotive $22.1M Series B; Consio $3.3M; Parloa $350M; Ambience $243M
<!-- landscape:movers:end -->

## Recent funding signals (last 150 days)

Parsed from press headlines (company must be the subject, valuations and "in talks" rumours excluded, duplicates across outlets collapsed). Amounts in other currencies are converted approximately.

<!-- landscape:funding:start -->
| Date | Company | Amount | Round | Segment | Source |
|---|---|--:|---|---|---|
| 2026-12-16 | SuperDial | $38.5M | – | Healthcare revenue cycle | [SuperDial raises US$38.5m to scale AI platform](https://news.google.com/rss/articles/CBMijAFBVV95cUxPbUtzR3ZUNEd6OWY3bHpLbm1ZMnFycjQ0LUpRX2NabG0wdUI0YUFTdjREVlYyYjRuQ2ktM296bWJyYVd5QzliNDl5M2NnWjZQMjJTcGRLRmZYQmxpZ3BMR3dVdjRCeE1UZTBNOVdSYXRGY2NpNV9sVWNIQU9NVHVfQU9LZEhlSE1TOXFqTA?oc=5) |
| 2026-12-15 | Vaani AI ✦ | $1M | – | Horizontal voice agents | [Vaani AI Raises $1 Million From Bajaj Finance To Develop Voi…](https://news.google.com/rss/articles/CBMirwFBVV95cUxOaWVJblV1OW04YmdiajcyTV9LdXN0WDlWZmR2cXFhOElURjFwRWU4MjdTa3ZWalpLazVReE8yOE9IelVwaUNDU0NValk5WnhqcUdnc0dxU3A0am1yV3c2TkFTUmxTdEtYYWFCWTltbUxqcU1wTng4MjA5WExJZkpFN2lYRzZwNUVLa0t0Q0lrTzhzMDZxVjc1enlFMGg3YTJ5N3NHblpLY3FrbGRJNzdN0gGvAUFVX3lxTE5pZUluVXU5bThiZ2JqNzJNX0t1c3RYOVZmZHZxcWE4SVRGMXBFZTgyN1NrdlZqWktrNVF4TzI4T0h6VXBpQ0NTQ1VqWTlaeGpxR2dzR3FTcDRqbXJXdzZOQVNSbFN0S1hhYUJZOW1tTGpxTXBOeDgyMDlYTElmSkU3aVhHNnA1RUtrS3RDSWtPOHMwNnFWNzV6eUUwaDdhMnk3c0duWktjcWtsZEk3N00?oc=5) |
| 2026-12-11 | Blynt ✦ | $6M | – | Horizontal voice agents | [Blynt raises €5.54 million with backing from Arthur Mensch t…](https://news.google.com/rss/articles/CBMi3gFBVV95cUxNOG5HclNjeGJYWVhvTGVzZnVpMkZzb0hRTkNlaXJxTmVYRUlfdTdtcGExT24yclRaR0lFLWV4SWQzaUM3WGtJVjhVZHRSRDFMalJKYnpHcUVmSkV0STRXVW1sRk05WFRma2RkMDhMajZYblYyTlNZLVRLMk1rakt2VllpdlZPejdDYVF1RGh3V0JKeFhoX0R6TkFQSGlHNEViMnBIWnV6UE1jNV9wNG02Y1RFSVZ1Sk4tcEFwLVUyRVR1TFg1ci1UUlNuX196aUlPLTlqS2pVZkFVV0hOLVE?oc=5) |
| 2026-12-09 | Auravoce ✦ | $800K | Seed | Horizontal voice agents | [Auravoce raises $800K seed from Sequoia for small-business v…](https://news.google.com/rss/articles/CBMiogFBVV95cUxQSHM1dGEyMzNJbm1IMEdZZUp0VUgyMXBOdEJXS0l1X3U3WktrVU8xZmxXUUw4LUtqaVlvN0tyZmJod0Nfd2JSQ05XTVRZdm9LNm81MVRDY1RaMHRNWVJTb2FibVFmNDdFcThFRUZ0elRHVl9HT2htWFN3M0tTZDR2ZmJmUjNqS3NWcVFBb2RzNE1RRWI0UUtNancwR2ZNVmdDdWc?oc=5) |
| 2026-12-08 | Tuner | $1.5M | Pre-Seed | Horizontal voice agents | [Tuner raises $1.5M pre-seed to test voice AI agents](https://news.google.com/rss/articles/CBMijAFBVV95cUxNN3phM3N3OW9iTmNhWHJ6RjJGMVVZcjc2TUJTOC1pUHUtOFB3bkZvWDZGTUktY19xUHBsQThoYnNMRFdxa0VjeTlWUnBoRm1VZmZRNjFLd193U0ZkcHRwZUZYQWlGMDVsZ1NrWjNVLXRoczZocHoxUzhZT3NmSFNmaVRXR2tZaWM0aUg4cw?oc=5) |
| 2026-12-04 | Dextr AI | $6.7M | – | Legal, travel and hospitality | [Dextr AI Raises $6.7M, Expands to 250 Properties](https://news.google.com/rss/articles/CBMiekFVX3lxTFBnTUlMd3Y2LVdvUjVpdXlaRm5uQkRHcTlpZTF6MVNZbzZveXl0OXlOckxtTDdSY3BIa3VGS01SNXBzcklGTGN6ZHVoT2t0WkdxTzg2S05OVlFHalNGWWJwbjJLd1B3SFIxbWR1YnBRTFdEbVlKcEdGXzJn?oc=5) |
| 2026-12-01 | Tacit ✦ | $93.5M | – |  | [Tacit Raises $93.5M From Samsung NEXT, Arm and Qualcomm for…](https://news.google.com/rss/articles/CBMiU0FVX3lxTE9IbEVHdnhnd0V6YWdFblh6WmpDT0dXdTBXUTFXTEY3cW9MLWtROVo0OTM2UjVMM2t3UHVNZTh2OXR3elhIb2dTRk1vdG1zaFQ1Wl9J?oc=5) |
| 2026-11-27 | HappyRobot | $6.2M | – | Logistics and fleet | [HappyRobot closes $6.2M in three deals in 48 hours, a new re…](https://news.google.com/rss/articles/CBMinAFBVV95cUxOc1dhbW5TVWpVR1JnS2c4OGs1VGNBb0dQeEVDYm5FUUFBc1BES05TQzlMb1Nzd0pMT2Juam5xV3NJTkJqRVZ3akJESno0V1BZTzVsUEc5SHJwUGVTVzhyaUJwLXp5cmpxSXRqMWlwYnI1M1JfVzl5SDl6MFBQdWRxRDFoTXRsSThORHBkQkNTMkJiaXJzMzlLbzl6LXI?oc=5) |
| 2026-11-25 | Elbic | $3M | – | Horizontal voice agents | [YC-backed Elbic raises $3M to keep AI phone calls off US ser…](https://news.google.com/rss/articles/CBMif0FVX3lxTE1yYWR6dnVPRl9ldi04U1Q1Z3I2ZG9fbFNoZ09RQ1lOTy1sTlh3OThyVkU3OVE3dVh5a3U1WWVteU43bnRtZ0RCaGJEWVNYYnlURDdhYW1aQ0VmdWJYWmdYdzFpeUhGOEJEOEdRaGxFYXJXQ3d1b0xzTldFckpudWc?oc=5) |
| 2026-11-25 | Permut ✦ | $3.2M | – | Horizontal voice agents | [Permut raises €3M to turn conversational AI into a revenue d…](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNejMtNEx6ZmhQc2Nyb1BpRHJLU0phYWM3M0xGS2VRUFlCLUg1UXhiN2NuMmVCaDg1ZFkwQnh2V0dBcWVqTmhoVHZhcEFyVFlVTFFBTE10c2JRWlU0RFVic0N6LWs3ZUVpZFA2a3dFY3BWWnUxejhPT0xmQ3d0WEtSR2pYNnpBeUVudE9ZeFZCOWNoUmVKT1pBblJxb04tQnFIaUFFSXZ3SDNJQQ?oc=5) |
| 2026-11-17 | Karta AI | $3.4M | Seed | Orchestration and runtime | [Karta AI raises Rs 28.52 crore in seed funding led by Peer C…](https://news.google.com/rss/articles/CBMiuwFBVV95cUxOSDU5Yk5HRzVMODdTMEtBc21kczFOWXpITmJadE1tc2gzRDlmS184WWxmckNBZWgwWnp1MmdhbWFRMzRWNHcweXpldHk1NDNwUkE0MW9IQ2dkTndvaWQzd24xWmNwMS1ZRkF6NkJiVnpkUFpmeE9iZW4xUG5uRnhrM3NOdmJzVzczNmpWS3h1WjNWN2YyQnI1Mjd5NUxXbF9uQVJwMk1kRWowMUt2aHIyTlFzYjcxaHlRbG1F?oc=5) |
| 2026-11-11 | Helix ✦ | $6.2M | Pre-Seed |  | [Helix Raises $6.2M Pre-Seed for On-Device Voice Verification](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQNnVSRFgybkpYb3prWG9USU5ZMlRqNTk3VURwd3R4WUwtWDlrbXU2NEdHcE9GYl82eUpYb1VEcHhndGtLajNDWGpfNUU5SFRkSURnTVFvVDNiSFdCVWdjNDczZXhOM1VKel93cy0tMHphSkZjc05yaFBOc0FCQVV2LTE4c3pRdHJs?oc=5) |
| 2026-11-04 | KrosAI ✦ | $135K | – | Horizontal voice agents | [KrosAI Raises USD 135 K To Expand AI Voice Infrastructure Ac…](https://news.google.com/rss/articles/CBMijAFBVV95cUxNeGt1bEdIS1U1TUN2SnBuQ3hkajVoUjBiamdyYV9iOEdFZHZHZmxzdzczRkRid2xieU9od2x3U0lsTWtLaU1vUHFjUmRzUkpsbE55S0ZXNURoT0NhVjljZlVYVHhHa1NFeFFOX0FBYTVrSHdGOWtIdUtxWGgyckJhTVJhQ2twR29CVFFIUA?oc=5) |
| 2026-11-03 | Guava ✦ | $12.5M | – | Horizontal voice agents | [Exclusive: AI voice startup Guava raises $12.5M](https://news.google.com/rss/articles/CBMilgFBVV95cUxPaFlkYmY5NnZ3ZHFvMHdxem0wS1lYSzA1eWY2Y3J1VENlRGtURnRnc0VqQU1VSUtmaHBpdnlaQ1NBNk1tSHd4ak9jcEw0NzU3XzM3SkRnbm5hOHp0RVpxcHpyUWFxN3dNRnFfS2dELUVKQTV1SXBQbGxtTlZVc1F2WlJWd3VkRHdOZkJOQnpZSjF2eW1sLVE?oc=5) |
| 2026-10-26 | Hunar.AI ✦ | $4.8M | – | Horizontal voice agents | [Hunar.AI raises Rs 40 Cr in funding to expand conversational…](https://news.google.com/rss/articles/CBMi8AFBVV95cUxOTHZSV2N2V09XNE1FdmIyUV9ockloaUxpSG1yWG5INUJjaFljYTJ4OEYyV0hONTRPNGhrSVNYdjI3TW85dFVFdTV4Ni14bUtvcmRRQ0lqRUxyTzNSbTFEUzlhaHoxMUYtd0dlMUlUN3l1QjJBR01PeElFN2habmlkZ3VDT3JrWWwtOG12V1VVOUtLTk85RG5PNXp3LWFzcnpHczhidkxZUXdYaDhWQ3VlZ1YzQ1kwZFIyREZHLVJDenFwQTBfWTFRZU1zOEVjMFh1NDFWYlh6Rnd1S0FLU1d1clhFX1JfVTVjZmFpaDRJR3g?oc=5) |

✦ = not yet on the main ranking (watchlist).
<!-- landscape:funding:end -->

## Where the market is heating up

*Heat* blends 30-day press volume with funding detected over 24 months. **Hot and open** segments have momentum without a crowd; **hot and crowded** is where funded rivals and incumbents collide.

<!-- landscape:segments:start -->
| Segment | Layer | Cos. | 🔥 | Press 30d | Funding detected (24m) | Heat | Position | Current leaders |
|---|---|--:|--:|--:|--:|--:|---|---|
| Speech-to-speech models | Infrastructure | 6 | 0 | 94 | $500M | 77 | Hot and open | Google, OpenAI, xAI |
| Speech recognition | Infrastructure | 7 | 0 | 59 | $965M | 76 | Hot and crowded | OpenAI, ElevenLabs, NVIDIA |
| Enterprise customer service | Application | 22 | 0 | 25 | $1.3B | 67 | Hot and crowded | ElevenLabs, PolyAI, SoundHound AI |
| Reasoning models | Infrastructure | 6 | 0 | 125 | n/a | 60 | Hot and open | Google, OpenAI, Cohere |
| Text to speech | Infrastructure | 6 | 1 | 15 | $654M | 50 | Hot and open | ElevenLabs, Deepgram, Rime |
| Contact centre incumbents | Application | 17 | 0 | 68 | n/a | 44 | Hot and crowded | Google, Microsoft, Salesforce |
| Real estate and property | Application | 6 | 0 | 1 | $600M | 33 | Hot and open | Elise AI, Upfirst, Entrata |
| Healthcare front office | Application | 9 | 1 | 2 | $343M | 28 | Hot and crowded | Assort Health, Hyro, Notable |
| Orchestration and runtime | Infrastructure | 8 | 1 | 1 | $285M | 24 | Hot and crowded | LiveKit, Pipecat, Vapi |
| Horizontal voice agents | Application | 11 | 0 | 6 | $60.1M | 22 | Hot and crowded | Sela, Elbic, Modulate |
| Legal, travel and hospitality | Application | 11 | 1 | 3 | $96.9M | 20 | Hot and crowded | Upfirst, Canary Technologies, RateGain |
| Logistics and fleet | Application | 3 | 1 | 0 | $258M | 18 | Quiet | HappyRobot, FleetWorks, LoadPartner |
| Ambient documentation | Application | 5 | 0 | 0 | $243M | 18 | Quiet | Corti, Ambience, Suki |
| India | Application | 6 | 1 | 4 | $10M | 14 | Quiet | Gnani.ai, Yellow.ai, SquadStack |
| Healthcare revenue cycle | Application | 6 | 1 | 1 | $53.5M | 14 | Quiet | SuperDial, Infinitus, Tennr |
| Recruiting and screening | Application | 6 | 2 | 0 | $135M | 13 | Quiet | HeyMilo, micro1, Apriora |
| Patient outreach | Application | 4 | 0 | 0 | $126M | 13 | Quiet | Hippocratic AI, careCycle, OMI |
| Home services and front desk | Application | 7 | 2 | 0 | $125M | 13 | Mature and crowded | Avoca, Rosie, Sameday AI |
| Audio and turn detection | Infrastructure | 5 | 1 | 0 | $100M | 11 | Quiet | LiveKit, Krisp, Pipecat |
| Telephony and transport | Infrastructure | 6 | 0 | 4 | n/a | 11 | Quiet | Twilio, Telnyx, Vonage |
| Restaurants and QSR | Application | 6 | 1 | 0 | $39.5M | 7 | Quiet | Loman.ai, Slang.ai, SYNQ3 |
| Evaluation and observability | Infrastructure | 6 | 1 | 0 | $30.4M | 6 | Quiet | Coval, Maxim AI, Cekura |
| Insurance | Application | 8 | 3 | 1 | n/a | 5 | Mature and crowded | Strada, Liberate, Sonant AI |
| Banking and credit unions | Application | 5 | 0 | 1 | n/a | 5 | Quiet | Glia, Eltropy, Backbase |
| Sales and enablement | Application | 6 | 1 | 1 | n/a | 5 | Quiet | Vogent, Alta, CallHippo |
| Auto dealerships | Application | 6 | 2 | 0 | $22.1M | 5 | Quiet | Brooke.ai, Numa, Stella Automotive |
| Government and emergency | Application | 5 | 1 | 0 | $14M | 4 | Quiet | Prepared, Aurelian, Code Four |
| Retail and e-commerce | Application | 5 | 0 | 0 | $3.3M | 2 | Quiet | Gladly, Kustomer, Consio |
| Financial services and collections | Application | 8 | 1 | 0 | n/a | 0 | Mature and crowded | Floatbot, Skit.ai, Domu |
<!-- landscape:segments:end -->

## Watchlist: new players the engine found

Not yet on the main ranking. Confidence combines voice relevance, number of independent sources and a website check. At 0.70+ with a verified site and a classifiable segment, a candidate is promoted automatically.

<!-- landscape:watchlist:start -->
| Candidate | Likely segment | Confidence | Evidence | Latest evidence |
|---|---|--:|---|---|
| [Vaani AI](https://vaani.dev) | Horizontal voice agents | 0.69 | funding | [CIOL: Vaani AI Raises $1 Million From Bajaj Finance To Develop Voice AI Infrastructure](https://news.google.com/rss/articles/CBMirwFBVV95cUxOaWVJblV1OW04YmdiajcyTV9LdXN0WDlWZmR2cXFhOElURjFwRWU4MjdTa3ZWalpLazVReE8yOE9IelVwaUNDU0NValk5WnhqcUdnc0dxU3A0am1yV3c2TkFTUmxTdEtYYWFCWTltbUxqcU1wTng4MjA5WExJZkpFN2lYRzZwNUVLa0t0Q0lrTzhzMDZxVjc1enlFMGg3YTJ5N3NHblpLY3FrbGRJNzdN0gGvAUFVX3lxTE5pZUluVXU5bThiZ2JqNzJNX0t1c3RYOVZmZHZxcWE4SVRGMXBFZTgyN1NrdlZqWktrNVF4TzI4T0h6VXBpQ0NTQ1VqWTlaeGpxR2dzR3FTcDRqbXJXdzZOQVNSbFN0S1hhYUJZOW1tTGpxTXBOeDgyMDlYTElmSkU3aVhHNnA1RUtrS3RDSWtPOHMwNnFWNzV6eUUwaDdhMnk3c0duWktjcWtsZEk3N00?oc=5) |
| [Callback](https://trycallback.com) | Horizontal voice agents | 0.69 | launch-hn | [1 points](https://news.ycombinator.com/item?id=50906706) |
| [Blynt](https://blynt.ai) | Horizontal voice agents | 0.69 | funding | [EU-Startups: Blynt raises €5.54 million with backing from Arthur Mensch to help companies](https://news.google.com/rss/articles/CBMi3gFBVV95cUxNOG5HclNjeGJYWVhvTGVzZnVpMkZzb0hRTkNlaXJxTmVYRUlfdTdtcGExT24yclRaR0lFLWV4SWQzaUM3WGtJVjhVZHRSRDFMalJKYnpHcUVmSkV0STRXVW1sRk05WFRma2RkMDhMajZYblYyTlNZLVRLMk1rakt2VllpdlZPejdDYVF1RGh3V0JKeFhoX0R6TkFQSGlHNEViMnBIWnV6UE1jNV9wNG02Y1RFSVZ1Sk4tcEFwLVUyRVR1TFg1ci1UUlNuX196aUlPLTlqS2pVZkFVV0hOLVE?oc=5) |
| [Auravoce](https://auravoce.com) | Horizontal voice agents | 0.69 | funding | [Dealroom: Auravoce raises $800K seed from Sequoia for small-business voice AI](https://news.google.com/rss/articles/CBMiogFBVV95cUxQSHM1dGEyMzNJbm1IMEdZZUp0VUgyMXBOdEJXS0l1X3U3WktrVU8xZmxXUUw4LUtqaVlvN0tyZmJod0Nfd2JSQ05XTVRZdm9LNm81MVRDY1RaMHRNWVJTb2FibVFmNDdFcThFRUZ0elRHVl9HT2htWFN3M0tTZDR2ZmJmUjNqS3NWcVFBb2RzNE1RRWI0UUtNancwR2ZNVmdDdWc?oc=5) |
| [rapidaai](https://rapida.ai) | Horizontal voice agents | 0.67 | github | [768 stars on voice-ai](https://github.com/rapidaai/voice-ai) |
| [Presto](https://presto.com) | Restaurants and QSR | 0.69 | funding | [Pulse 2.0: Presto Raises $10 Million To Expand Voice AI For Restaurant Drive-Thrus](https://news.google.com/rss/articles/CBMilAFBVV95cUxQRURsbFhUZG1maGpGYk44bjJhSVlIYThFTENRa1lRRmw5bGxLZW8wejFkQlNjTzFTU3NiSHhzWk1ZaHlMVy1RY0JhVXJsSk96OUlsd1pRQ2lzSHJ0ajBfYWRQUThKMDhPQXRRS01mQ3MyMUd6emxiSU5tWUJLTkpLSngtWjQ0VFY2eVVGQlQ1Q3dsbHVv0gGaAUFVX3lxTE5PODNtRFdOeXJETlNGbXJJVzlrSGRzLVhEcEtkNEZKZXNOSkNRVFhVYUdpd19pU1p0N3o1bHE2bGlTelZHVElNRVFhc2ZkTm5wNkZjVGtxcVFZbVA2aFNXMkQ1MHVCeXVwVVFVakhrLWhvOVM2UGM4X3hqM2J5cmV3VG9ydXhzMnlRY2hzNllWZjdlTHRlZmVPb3c?oc=5) |
| [Navana.ai](https://navana.ai) | Orchestration and runtime | 0.69 | funding | [Elets BFSI: Navana.ai Raises ₹40 Crore in Series A to Scale Voice AI for BFSI](https://news.google.com/rss/articles/CBMipgFBVV95cUxNeGtEck5DU3kzS1RtM0pCamxuTmI5NXd2S2dLQi03Tzl1Y2hJeTY0Q3d0OGRCc2pSRUtwMS1lVllMTmxQN1M1VkIwUkotcC1HbmtqZ0VDeVhlcGlfSlRqSE43eWVtV2kxbnFlU1dqUHJmZVVPWTBKcWN4cWJ4NzJ3UHg5djVUbU9qcUpvYzljdnJ3Y2szcUZzYXZLeThsWUE4NkU5anV3?oc=5) |
| [fluxions-ai](https://fluxions.ai/blog/vui-launch) | Text to speech | 0.67 | github | [793 stars on vui](https://github.com/fluxions-ai/vui) |
| [izwi-ai](https://docs.izwiai.com/) | Text to speech | 0.67 | github | [512 stars on izwi](https://github.com/izwi-ai/izwi) |
| [Permut](https://permut.ai) | Horizontal voice agents | 0.69 | funding | [Tech.eu: Permut raises €3M to turn conversational AI into a revenue driver for brands](https://news.google.com/rss/articles/CBMiqgFBVV95cUxNejMtNEx6ZmhQc2Nyb1BpRHJLU0phYWM3M0xGS2VRUFlCLUg1UXhiN2NuMmVCaDg1ZFkwQnh2V0dBcWVqTmhoVHZhcEFyVFlVTFFBTE10c2JRWlU0RFVic0N6LWs3ZUVpZFA2a3dFY3BWWnUxejhPT0xmQ3d0WEtSR2pYNnpBeUVudE9ZeFZCOWNoUmVKT1pBblJxb04tQnFIaUFFSXZ3SDNJQQ?oc=5) |
| [Hunar.AI](https://hunar.ai) | Horizontal voice agents | 0.69 | funding | [People Matters - HR News: Hunar.AI raises Rs 40 Cr in funding to expand conversational AI](https://news.google.com/rss/articles/CBMi8AFBVV95cUxOTHZSV2N2V09XNE1FdmIyUV9ockloaUxpSG1yWG5INUJjaFljYTJ4OEYyV0hONTRPNGhrSVNYdjI3TW85dFVFdTV4Ni14bUtvcmRRQ0lqRUxyTzNSbTFEUzlhaHoxMUYtd0dlMUlUN3l1QjJBR01PeElFN2habmlkZ3VDT3JrWWwtOG12V1VVOUtLTk85RG5PNXp3LWFzcnpHczhidkxZUXdYaDhWQ3VlZ1YzQ1kwZFIyREZHLVJDenFwQTBfWTFRZU1zOEVjMFh1NDFWYlh6Rnd1S0FLU1d1clhFX1JfVTVjZmFpaDRJR3g?oc=5) |
| [KrosAI](https://krosai.com) | Horizontal voice agents | 0.69 | funding | [WeeTracker: KrosAI Raises USD 135 K To Expand AI Voice Infrastructure Across Africa](https://news.google.com/rss/articles/CBMijAFBVV95cUxNeGt1bEdIS1U1TUN2SnBuQ3hkajVoUjBiamdyYV9iOEdFZHZHZmxzdzczRkRid2xieU9od2x3U0lsTWtLaU1vUHFjUmRzUkpsbE55S0ZXNURoT0NhVjljZlVYVHhHa1NFeFFOX0FBYTVrSHdGOWtIdUtxWGgyckJhTVJhQ2twR29CVFFIUA?oc=5) |
| Guava | Horizontal voice agents | 0.65 | funding | [The American Bazaar: Guava secures $12.5 million seed funding to scale its AI voice agent](https://news.google.com/rss/articles/CBMisgFBVV95cUxOcld6M1NXRjlhUTBicnVhZU1OeVJTNEJIV1JDR2FLUWRCN3N6R0tfc2RfVklKQmUwUHhwOVlmX2ZHX2VNdms0SWRobG5zcnkxenlTbWFHZHVzVW9BTXJpMGd4eVdONUdBdnJ1Z1R0b21Ra2Iwb1dBQkRRN1Q2MmJoXzFxOUY4WEtCNFdPSjZfUjRlS0ZKUmNrbUdyOHR2eUlzMEdUczJlMGFiTE1DTklvVE53?oc=5) |
| [bolna-ai](https://www.bolna.ai) | Horizontal voice agents | 0.61 | github | [852 stars on bolna](https://github.com/bolna-ai/bolna) |
| [Hellobot](https://hellobot.com) | Horizontal voice agents | 0.69 | funding | [Dealroom: Hellobot raises $1.3M, moves HQ to Wrocław to scale voice AI](https://news.google.com/rss/articles/CBMilwFBVV95cUxOZWZVbFdYaVN4OU5kdWtaR2R6b2xGdTlNZ0Ffc0xVVUg5MDFrSWYwMU5JN2wxdUl4cEJMT1RSX25rUld0ZkhvYWlTV2RXVVliSmJXZkZJaUF4WVphbkpyQ3I4aDFvTHI2UGEzTkdVSWFiNG1fc084azduV2ZvbkFIUlVwZEJzTnVwcExvY0k1T2o3OXRVdWZn?oc=5) |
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
