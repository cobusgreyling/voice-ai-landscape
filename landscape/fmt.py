from __future__ import annotations


def money(usd: float | None) -> str:
    if not usd:
        return "n/a"
    if usd >= 1e9:
        return f"${usd / 1e9:.1f}B".replace(".0B", "B")
    if usd >= 1e8:
        return f"${usd / 1e6:.0f}M"
    if usd >= 1e6:
        return f"${usd / 1e6:.1f}M".replace(".0M", "M")
    return f"${usd / 1e3:.0f}K"


def arrow(change: int, new: bool = False) -> str:
    if new:
        return "NEW"
    if change > 0:
        return f"▲{change}"
    if change < 0:
        return f"▼{-change}"
    return "–"


def md(text: str | None) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def link(name: str, url: str | None) -> str:
    return f"[{md(name)}]({url})" if url else md(name)
