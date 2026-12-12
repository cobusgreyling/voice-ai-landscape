(function () {
  "use strict";
  const D = window.LANDSCAPE;
  const $ = (s, r) => (r || document).querySelector(s);
  const byId = Object.fromEntries(D.companies.map((c) => [c.id, c]));
  const WEIGHT_LABEL = {
    momentum_news: "Press momentum", momentum_hn: "Hacker News", open_source: "Open source", funding: "Funding",
    consensus: "Analyst consensus", scale: "Scale prior", product_evidence: "Product evidence",
  };
  const state = { view: "map", q: "", kind: "", tier: "", hot: false, auto: false, sort: "rank", dir: 1 };

  function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v === null || v === undefined || v === false) continue;
      if (k === "class") el.className = v;
      else if (k === "text") el.textContent = v;
      else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? "" : v);
    }
    for (const kid of kids.flat()) if (kid !== null && kid !== undefined && kid !== false) el.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
    return el;
  }
  const money = (n) => !n ? "n/a" : n >= 1e9 ? "$" + (n / 1e9).toFixed(1).replace(/\.0$/, "") + "B" : n >= 1e7 ? "$" + Math.round(n / 1e6) + "M" : n >= 1e6 ? "$" + (n / 1e6).toFixed(1).replace(/\.0$/, "") + "M" : "$" + Math.round(n / 1e3) + "K";
  const delta = (c) => c.new ? h("span", { class: "up", text: "NEW" }) : c.rank_change > 0 ? h("span", { class: "up", text: "▲" + c.rank_change }) : c.rank_change < 0 ? h("span", { class: "down", text: "▼" + -c.rank_change }) : h("span", { class: "flat", text: "–" });
  const safeUrl = (u) => (u && /^https?:\/\//i.test(u)) ? u : null;
  const quadClass = (q) => "quad " + (q === "Hot and open" ? "q-hot-open" : q === "Hot and crowded" ? "q-hot-crowded" : "");

  function matches(c) {
    if (state.kind && c.kind !== state.kind) return false;
    if (state.tier && c.tier !== state.tier) return false;
    if (state.hot && !c.hot) return false;
    if (state.auto && !c.auto) return false;
    if (state.q) {
      const hay = (c.name + " " + c.segment_names.join(" ") + " " + c.products.join(" ") + " " + c.kind_label).toLowerCase();
      return state.q.toLowerCase().split(/\s+/).every((t) => hay.includes(t));
    }
    return true;
  }
  const filtering = () => state.q || state.kind || state.tier || state.hot || state.auto;

  function chip(c) {
    return h("button", { class: `chip t-${c.tier}${c.auto ? " auto" : ""}${filtering() && !matches(c) ? " dim" : ""}`, title: `${c.name}: score ${c.score.toFixed(1)}, rank #${c.rank}`, onclick: () => openDrawer(c.id) },
      h("span", { class: "dot" }), c.name, c.hot ? h("span", { class: "hot", text: "🔥" }) : null);
  }

  function viewMap() {
    const out = [h("div", { class: "legend" },
      h("span", {}, h("i", { style: "background:var(--leader)" }), "Leader (top 10%)"), h("span", {}, h("i", { style: "background:var(--contender)" }), "Contender"),
      h("span", {}, h("i", { style: "background:var(--emerging)" }), "Emerging"), h("span", {}, h("i", { style: "background:var(--watch)" }), "Watch"),
      h("span", {}, "🔥 flagged hot by an analyst map"), h("span", {}, "dashed = auto-discovered"))];
    const segStats = Object.fromEntries(D.segments.map((s) => [s.id, s]));
    for (const layer of D.layers) {
      out.push(h("h2", { class: "layer", text: layer.name }), h("p", { class: "layer-d", text: layer.description }));
      const grid = h("div", { class: "grid" });
      for (const [sid, meta] of Object.entries(D.segment_meta)) {
        if (meta.layer !== layer.id || !segStats[sid]) continue;
        const st = segStats[sid];
        const members = D.companies.filter((c) => c.segments.includes(sid)).sort((a, b) => a.segment_rank[sid] - b.segment_rank[sid]);
        grid.append(h("div", { class: "card" },
          h("h3", {}, h("span", { text: meta.name }), h("span", { class: quadClass(st.quadrant), text: st.quadrant })),
          h("p", { class: "desc", text: `${meta.description} ${st.companies} companies · ${st.news_30d} press mentions (30d) · ${money(st.funding_24m_usd)} funding detected` }),
          h("div", { class: "chips" }, members.map(chip))));
      }
      out.push(grid);
    }
    return out;
  }

  const COLS = [
    ["rank", "#", true, (c) => c.rank], ["delta", "Δ", false, null], ["name", "Company", true, (c) => c.name.toLowerCase()],
    ["kind", "Type", true, (c) => c.kind_label], ["seg", "Segments", false, null], ["score", "Score", true, (c) => -c.score],
    ["tier", "Tier", false, null], ["news", "Press 30d", true, (c) => -(c.news_30d || 0)], ["funding", "Largest round", true, (c) => -(c.funding_usd || 0)],
  ];
  function viewBoard() {
    const rows = D.companies.filter(matches);
    const col = COLS.find((c) => c[0] === state.sort);
    if (col && col[3]) rows.sort((a, b) => { const x = col[3](a), y = col[3](b); return (x < y ? -1 : x > y ? 1 : 0) * state.dir; });
    const head = h("tr", {}, COLS.map(([key, label, sortable]) => h("th", { class: (sortable ? "sortable " : "") + (["rank", "score", "news", "funding"].includes(key) ? "num" : ""), onclick: sortable ? () => { state.dir = state.sort === key ? -state.dir : 1; state.sort = key; render(); } : null, "aria-sort": state.sort === key ? (state.dir > 0 ? "ascending" : "descending") : null }, label + (state.sort === key ? (state.dir > 0 ? " ↑" : " ↓") : ""))));
    const body = rows.map((c) => h("tr", { onclick: () => openDrawer(c.id), tabindex: "0", onkeydown: (e) => e.key === "Enter" && openDrawer(c.id) },
      h("td", { class: "num", text: c.rank }), h("td", {}, delta(c)), h("td", {}, h("b", { text: c.name }), c.hot ? h("span", { class: "hot", text: " 🔥" }) : null),
      h("td", { text: c.kind_label }), h("td", { text: c.segment_names.slice(0, 2).join(", ") + (c.segment_names.length > 2 ? ` +${c.segment_names.length - 2}` : "") }),
      h("td", { class: "num" }, h("b", { text: c.score.toFixed(1) })), h("td", {}, h("span", { class: "tier " + c.tier, text: c.tier })),
      h("td", { class: "num", text: c.news_30d ?? "–" }), h("td", { class: "num", text: money(c.funding_usd) })));
    return [h("div", { class: "tbl-wrap" }, h("table", {}, h("thead", {}, head), h("tbody", {}, body))),
      rows.length ? null : h("p", { class: "empty", text: "No companies match these filters." })];
  }

  function viewSegments() {
    const W = 900, H = 420, P = { l: 52, r: 20, t: 16, b: 40 };
    const S = D.segments;
    const maxN = Math.max(...S.map((s) => s.companies)) + 1, maxH = Math.max(...S.map((s) => s.heat)) * 1.08 || 1;
    const x = (n) => P.l + (n / maxN) * (W - P.l - P.r), y = (v) => H - P.b - (v / maxH) * (H - P.t - P.b);
    const ns = [...S].map((s) => s.companies).sort((a, b) => a - b), hs = [...S].map((s) => s.heat).sort((a, b) => a - b);
    const mn = ns[Math.floor(ns.length / 2)], mh = hs[Math.floor(hs.length / 2)];
    const NS = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(NS, "svg"); svg.setAttribute("viewBox", `0 0 ${W} ${H}`); svg.setAttribute("role", "img"); svg.setAttribute("aria-label", "Segment heat versus number of companies");
    const add = (tag, attrs, text) => { const e = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v); if (text) e.textContent = text; svg.append(e); return e; };
    add("line", { x1: x(mn + 0.5), x2: x(mn + 0.5), y1: P.t, y2: H - P.b, stroke: "var(--line)", "stroke-dasharray": "4 4" });
    add("line", { x1: P.l, x2: W - P.r, y1: y(mh), y2: y(mh), stroke: "var(--line)", "stroke-dasharray": "4 4" });
    add("text", { x: P.l + 6, y: P.t + 12 }, "HOT AND OPEN"); add("text", { x: W - P.r - 6, y: P.t + 12, "text-anchor": "end" }, "HOT AND CROWDED");
    add("text", { x: P.l + 6, y: H - P.b - 8 }, "QUIET"); add("text", { x: W - P.r - 6, y: H - P.b - 8, "text-anchor": "end" }, "MATURE AND CROWDED");
    add("text", { x: W / 2, y: H - 8, "text-anchor": "middle" }, "Companies in segment →"); add("text", { x: 14, y: H / 2, transform: `rotate(-90 14 ${H / 2})`, "text-anchor": "middle" }, "Heat (press + funding) →");
    const placed = [];
    const free = (bx) => !placed.some((o) => bx.x0 < o.x1 && bx.x1 > o.x0 && bx.y0 < o.y1 && bx.y1 > o.y0);
    for (const s of [...S].sort((a, b) => b.heat - a.heat)) {
      const cx = x(s.companies), cy = y(s.heat), r = 6 + Math.min(s.hot, 5) * 1.5;
      const c = add("circle", { cx, cy, r, tabindex: "0" }); c.addEventListener("click", () => { state.view = "board"; state.q = s.name.split(" ")[0]; syncUI(); render(); });
      const t = document.createElementNS(NS, "title"); t.textContent = `${s.name}: ${s.companies} companies, heat ${s.heat}`; c.append(t);
      const label = s.name.length > 26 ? s.name.slice(0, 25) + "…" : s.name, w = label.length * 5.6;
      const flip = cx + 12 + w > W - P.r;
      const box = { x0: flip ? cx - 12 - w : cx + 12, x1: flip ? cx - 12 : cx + 12 + w, y0: cy - 7, y1: cy + 7 };
      placed.push({ x0: cx - r, x1: cx + r, y0: cy - r, y1: cy + r });
      if (free(box)) { placed.push(box); add("text", { x: flip ? cx - 12 : cx + 12, y: cy + 4, class: "lbl", "text-anchor": flip ? "end" : "start" }, label); }
    }
    const rows = S.map((s) => h("tr", {}, h("td", { text: s.name }), h("td", { text: s.layer }), h("td", { class: "num", text: s.companies }), h("td", { class: "num", text: s.hot }),
      h("td", { class: "num", text: s.news_30d }), h("td", { class: "num", text: money(s.funding_24m_usd) }), h("td", { class: "num", text: s.heat.toFixed(0) }),
      h("td", {}, h("span", { class: quadClass(s.quadrant), text: s.quadrant })), h("td", { text: s.leaders.map((i) => byId[i].name).join(", ") })));
    return [h("p", { class: "note", text: "Heat blends 30-day press volume and detected funding over 24 months (square-root scaled). Hot and open segments have momentum without a crowd: where a new entrant has the most room. Hot and crowded segments are where incumbents and funded rivals compete hardest. Dashed lines mark the medians." }),
      h("div", { class: "scatter" }, svg),
      h("div", { class: "tbl-wrap" }, h("table", {}, h("thead", {}, h("tr", {}, ["Segment", "Layer", "Cos.", "Hot", "Press 30d", "Funding 24m", "Heat", "Position", "Leaders"].map((t, i) => h("th", { class: i >= 2 && i <= 6 ? "num" : "", text: t })))), h("tbody", {}, rows)))];
  }

  function viewWatch() {
    const q = state.q.toLowerCase();
    const list = D.candidates.filter((c) => !q || (c.name + " " + (c.segment_name || "") + " " + c.description).toLowerCase().includes(q));
    if (!list.length) return [h("p", { class: "empty", text: "No candidates in the queue." })];
    return [h("p", { class: "note", text: "Companies the discovery engine found (YC directory, Launch HN, GitHub, funding headlines) that are not yet on the main ranking. Confidence reflects voice relevance, number of independent sources and a website check. Strong candidates are promoted automatically; the rest await review." }),
      h("div", { class: "cands" }, list.map((c) => h("div", { class: "card cand" },
        h("h3", {}, h("span", {}, safeUrl(c.website) ? h("a", { href: c.website, target: "_blank", rel: "noopener", text: c.name }) : c.name), h("span", { class: "quad", text: c.segment_name || "unclassified" })),
        h("p", { class: "desc", text: c.description.slice(0, 200) }),
        h("div", { class: "conf" }, h("span", { text: "confidence " + c.confidence.toFixed(2) }), h("div", { class: "bar" }, h("i", { style: `width:${Math.round(c.confidence * 100)}%` }))),
        h("div", {}, c.signals.map((s) => h("span", { class: "tag", text: s })), c.funding ? h("span", { class: "tag", text: "raised " + money(c.funding.amount_usd) }) : null),
        h("ul", { class: "note", style: "padding-left:16px;margin:8px 0 0" }, c.sources.slice(0, 2).map((s) => h("li", {}, safeUrl(s.url) ? h("a", { href: s.url, target: "_blank", rel: "noopener", text: (s.note || s.type).slice(0, 100) }) : (s.note || s.type)))))))];
  }

  function viewMovers() {
    const m = D.movers;
    const li = (c, right) => h("li", { onclick: () => openDrawer(c.id) }, h("span", { text: c.name }), right);
    const col = (title, items, empty) => h("div", {}, h("h3", { text: title }), items.length ? h("ul", { class: "list" }, items) : h("p", { class: "empty", text: empty }));
    const fund = (D.recent_funding || []).slice(0, 15).map((e) => h("li", {}, h("span", { text: `${e.name}${e.tracked ? "" : " ✦"} · ${money(e.amount_usd)} ${e.round || ""}` }), safeUrl(e.link) ? h("a", { href: e.link, target: "_blank", rel: "noopener", text: e.date }) : h("span", { text: e.date })));
    return [h("div", { class: "cols" },
      col("Climbing", m.up.map((c) => li(c, h("span", { class: "up", text: `▲${c.rank_change} to #${c.rank}` }))), "Movement appears after the second update."),
      col("Slipping", m.down.map((c) => li(c, h("span", { class: "down", text: `▼${-c.rank_change} to #${c.rank}` }))), "Movement appears after the second update."),
      col("New to the ranking", m.new.map((c) => li(c, h("span", { class: "up", text: `#${c.rank}` }))), "No new entrants this run."),
      col("Recent funding (150 days)", fund, "No funding headlines detected."))];
  }

  function openDrawer(id) {
    const c = byId[id]; if (!c) return;
    const body = $("#drawer-body"); body.replaceChildren();
    const w = D.weights, totalW = Object.entries(c.components).filter(([, v]) => v !== null).reduce((a, [k]) => a + w[k], 0);
    body.append(
      h("h2", {}, safeUrl(c.website) ? h("a", { href: c.website, target: "_blank", rel: "noopener", text: c.name }) : c.name, c.hot ? h("span", { class: "hot", text: " 🔥" }) : null),
      h("div", { class: "meta", text: `${c.kind_label} · ${c.segment_names.join(" · ")}${c.products.length ? " · " + c.products.join(", ") : ""}` }),
      h("div", { class: "big" }, h("div", { class: "n", text: c.score.toFixed(1) }), h("div", {}, h("div", { class: "tier " + c.tier, text: c.tier }), h("div", { class: "meta", text: `Rank #${c.rank} of ${D.companies.length} · data coverage ${Math.round(c.coverage * 100)}%` }), h("div", {}, delta(c), h("span", { class: "meta", text: c.new ? " new this run" : " since last run" })))),
      h("h4", { text: "Score breakdown" }));
    for (const [k, v] of Object.entries(c.components)) {
      body.append(h("div", { class: "comp" }, h("span", { text: `${WEIGHT_LABEL[k]} (${Math.round((w[k] / (totalW || 1)) * 100)}%)` }), v === null ? h("span", { text: "not applicable / no data" }) : h("div", { class: "bar" }, h("i", { style: `width:${Math.round(v * 100)}%` })), h("span", { text: v === null ? "" : Math.round(v * 100) })));
    }
    const kv = h("div", { class: "kv" });
    const row = (a, b) => { kv.append(h("span", { text: a }), h("b", { text: b })); };
    row("Press mentions (30d / 90d)", `${c.news_30d ?? "–"} / ${c.news_90d ?? "–"}`);
    row("Largest round (24m)", money(c.funding_usd));
    if (c.hn_points !== null && c.hn_points !== undefined) row("Hacker News points (90d)", String(c.hn_points));
    if (c.gh_stars !== null && c.gh_stars !== undefined) row("GitHub stars (org)", c.gh_stars.toLocaleString());
    row("Analyst maps", c.maps.filter((m) => m !== "maintainers").join(", ") || "none yet");
    body.append(h("h4", { text: "Signals" }), kv);
    if (c.funding && c.funding.title) body.append(h("h4", { text: "Funding evidence" }), h("ul", {}, h("li", {}, safeUrl(c.funding.link) ? h("a", { href: c.funding.link, target: "_blank", rel: "noopener", text: c.funding.title }) : c.funding.title, h("span", { class: "meta", text: " " + (c.funding.date || "") }))));
    if (c.news_latest.length) body.append(h("h4", { text: "Latest press" }), h("ul", {}, c.news_latest.map((n) => h("li", {}, h("a", { href: safeUrl(n.link) || "#", target: "_blank", rel: "noopener", text: n.title }), h("span", { class: "meta", text: ` ${n.source} · ${n.date}` })))));
    if (c.hn_top.length) body.append(h("h4", { text: "Hacker News" }), h("ul", {}, c.hn_top.map((n) => h("li", {}, h("a", { href: n.link, target: "_blank", rel: "noopener", text: n.title }), h("span", { class: "meta", text: ` ${n.points} pts` })))));
    if (c.gh_top.length) body.append(h("h4", { text: "Open source" }), h("ul", {}, c.gh_top.map((r) => h("li", {}, h("a", { href: r.link, target: "_blank", rel: "noopener", text: r.name }), h("span", { class: "meta", text: ` ★ ${r.stars.toLocaleString()}` })))));
    const sr = Object.entries(c.segment_rank);
    if (sr.length) body.append(h("h4", { text: "Rank within segment" }), h("ul", {}, sr.map(([s, r]) => h("li", { text: `${D.segment_meta[s].name}: #${r}` }))));
    if (c.note) body.append(h("h4", { text: "Notes" }), h("p", { class: "meta", text: c.note }));
    $("#drawer").classList.add("on"); $("#scrim").classList.add("on"); $("#drawer").setAttribute("aria-hidden", "false");
    $("#drawer-close").focus();
  }
  function closeDrawer() { $("#drawer").classList.remove("on"); $("#scrim").classList.remove("on"); $("#drawer").setAttribute("aria-hidden", "true"); }

  function render() {
    const main = $("#main"); main.replaceChildren();
    const view = { map: viewMap, board: viewBoard, segments: viewSegments, watch: viewWatch, movers: viewMovers }[state.view];
    main.append(...view());
    $("#filters").style.display = ["segments", "movers"].includes(state.view) ? "none" : "";
    document.querySelectorAll(".tabs button").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.view === state.view)));
    history.replaceState(null, "", "#" + state.view);
  }
  function syncUI() { $("#q").value = state.q; $("#f-kind").value = state.kind; $("#f-tier").value = state.tier; $("#f-hot").checked = state.hot; $("#f-auto").checked = state.auto; }

  function init() {
    const s = D.stats;
    const pill = (b, t) => h("span", { class: "pill" }, h("b", { text: b }), t);
    $("#pills").append(pill(s.companies, "companies"), pill(s.segments, "segments"), pill(s.candidates, "on watchlist"), pill(money(s.detected_funding_24m_usd), "funding detected (24m)"), pill(D.date, "last updated"));
    const kinds = [...new Set(D.companies.map((c) => c.kind))]; const labels = Object.fromEntries(D.companies.map((c) => [c.kind, c.kind_label]));
    kinds.forEach((k) => $("#f-kind").append(h("option", { value: k, text: labels[k] })));
    ["Leader", "Contender", "Emerging", "Watch"].forEach((t) => $("#f-tier").append(h("option", { value: t, text: t })));
    $("#q").addEventListener("input", (e) => { state.q = e.target.value; render(); });
    $("#f-kind").addEventListener("change", (e) => { state.kind = e.target.value; render(); });
    $("#f-tier").addEventListener("change", (e) => { state.tier = e.target.value; render(); });
    $("#f-hot").addEventListener("change", (e) => { state.hot = e.target.checked; render(); });
    $("#f-auto").addEventListener("change", (e) => { state.auto = e.target.checked; render(); });
    document.querySelectorAll(".tabs button").forEach((b) => b.addEventListener("click", () => { state.view = b.dataset.view; render(); }));
    $("#drawer-close").addEventListener("click", closeDrawer); $("#scrim").addEventListener("click", closeDrawer);
    document.addEventListener("keydown", (e) => e.key === "Escape" && closeDrawer());
    const hash = location.hash.slice(1); if (["map", "board", "segments", "watch", "movers"].includes(hash)) state.view = hash;
    render();
  }
  init();
})();
