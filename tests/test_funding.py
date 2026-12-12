from landscape.funding import funding_event, headline_subject, parse_amount


def test_parse_amount_units():
    assert parse_amount("raises $25M in Series A") == 25_000_000
    assert parse_amount("raises $1.5 billion") == 1_500_000_000
    assert parse_amount("raises $4.2 million seed") == 4_200_000
    assert parse_amount("no money here") is None


def test_company_must_be_the_subject():
    assert funding_event("Retell AI raises $40M Series B to scale voice agents", ["Retell AI"])["amount_usd"] == 40e6
    assert funding_event("Investors pile into Retell AI as Acme raises $40M", ["Retell AI"]) is None


def test_round_detection_and_valuation_ignored():
    ev = funding_event("Vapi secures $20M Series A at $200M valuation", ["Vapi"])
    assert ev["amount_usd"] == 20e6 and ev["round"] == "Series A"


def test_headline_subject():
    assert headline_subject("Speko raises $5M seed to build voice routing") == "Speko"
    assert headline_subject("Exclusive: Foo Labs lands $12M for AI phone agents") == "Foo Labs"
    assert headline_subject("Voice AI startup Bar raises money") == "Bar"


def test_valuations_and_rumours_are_not_rounds():
    assert funding_event("ElevenLabs in talks to raise funding at $33bn valuation", ["ElevenLabs"]) is None
    assert funding_event("ElevenLabs completes $300M employee tender offer", ["ElevenLabs"]) is None
    assert parse_amount("raises $150M at $1.2B valuation") == 150e6
    assert parse_amount("raises at a $4 billion valuation") is None


def test_possessive_subject_is_rejected():
    assert funding_event("PolyAI's ex-machine learning chief raises $20m for new robotics startup", ["PolyAI"]) is None


def test_same_round_from_many_outlets_collapses():
    from landscape.funding import dedupe_events
    evs = [{"amount_usd": 150e6, "date": "2026-08-04", "link": "a"}, {"amount_usd": 150e6, "date": "2026-08-06", "link": "b"},
           {"amount_usd": 150e6, "date": "2026-08-10", "link": "c"}, {"amount_usd": 40e6, "date": "2025-01-01", "link": "d"}]
    out = dedupe_events(evs)
    assert [e["link"] for e in out] == ["a", "d"]


def test_plain_words_match_case_sensitively():
    from landscape.util import contains_name
    assert contains_name("Notable raises $20M", "Notable")
    assert not contains_name("a notable voice AI deal", "Notable")
    assert contains_name("kore.ai raises", "Kore.ai")


def test_foreign_currency_and_descriptors():
    assert abs(funding_event("Navana.ai raises ₹40 Crore in Series A", ["Navana.ai"])["amount_usd"] - 4.8e6) < 1e3
    assert funding_event("Treble raises €5M", ["Treble"])["amount_usd"] == 5.4e6
    assert headline_subject("Iceland-based Treble raises $18 million") == "Treble"
    assert headline_subject("YC-backed Elbic raises $3M") == "Elbic"
    assert headline_subject("French AgTech startup Tellia raises €4.3 million") == "Tellia"


def test_valuation_headlines_report_the_round_not_the_valuation():
    assert parse_amount("EliseAI Raises $350M as Valuation Doubles to $4B") == 350e6
    assert parse_amount("raises $150M at a $1.2B valuation") == 150e6
    assert parse_amount("raises $20M, valued at $200M") == 20e6
