from landscape import render
from landscape.fmt import arrow, money


def test_money_format():
    assert money(None) == "n/a"
    assert money(25_000_000) == "$25M"
    assert money(1_500_000_000) == "$1.5B"
    assert money(4_200_000) == "$4.2M" and money(12_500_000) == "$12.5M" and money(350_000_000) == "$350M"
    assert money(500_000) == "$500K"


def test_arrow():
    assert arrow(3) == "▲3" and arrow(-2) == "▼2" and arrow(0) == "–" and arrow(0, True) == "NEW"


def test_replace_block_is_idempotent_and_preserves_prose():
    text = "intro\n<!-- landscape:x:start -->\nold\n<!-- landscape:x:end -->\noutro\n"
    once = render._replace_block(text, "x", "new")
    assert once == "intro\n<!-- landscape:x:start -->\nnew\n<!-- landscape:x:end -->\noutro\n"
    assert render._replace_block(once, "x", "new") == once
