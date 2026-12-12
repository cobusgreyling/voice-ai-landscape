from landscape import classify


def test_voice_relevance_ordering():
    strong = classify.voice_relevance("We build voice agents for dental clinics")
    weak = classify.voice_relevance("a platform with audio features")
    none = classify.voice_relevance("A math RPG for grade schoolers")
    assert strong > weak > none == 0


def test_segment_classification():
    seg, conf, _ = classify.classify("AI receptionist that answers missed calls for HVAC and plumbing contractors")
    assert seg == "home-services" and conf > 0.4
    seg, _, _ = classify.classify("Automated testing and simulation for voice agents: test voice agents before launch")
    assert seg == "evaluation-observability"
    seg, _, _ = classify.classify("A cooking blog")
    assert seg is None


def test_whole_word_matching():
    assert classify.has_voice_term("Our voice platform")
    assert not classify.has_voice_term("invoice automation")
