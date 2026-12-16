const $ = id => document.getElementById(id);
// textContent only, so a hostile URL can never run as HTML
function el(tag, text, cls) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (cls) node.className = cls;
  return node;
}

async function refresh() {
  const [stats, rows] = await Promise.all(
    ["/api/stats", "/api/history"].map(p => fetch(p).then(r => r.json())));
  $("stats").replaceChildren(...["Total", "Safe", "Suspicious", "Phishing"].map(k => {
    const box = el("div", "", k);
    box.append(el("dt", k), el("dd", stats[k]));
    return box;
  }));
  $("history").replaceChildren(...rows.map(r => {
    const tr = document.createElement("tr");
    tr.append(el("td", r.url), el("td", r.verdict, r.verdict), el("td", r.score), el("td", r.scanned_at));
    return tr;
  }));
  if (!rows.length) {
    const tr = document.createElement("tr");
    const td = el("td", "No scans yet. Paste a link above to start.");
    td.colSpan = 4;
    tr.append(td);
    $("history").append(tr);
  }
}

$("form").addEventListener("submit", async e => {
  e.preventDefault();
  const box = $("result");
  box.hidden = false;
  try {
    const res = await fetch("/api/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: $("url").value })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error);
    box.className = data.verdict;
    const list = document.createElement("ul");
    const reasons = data.reasons.length ? data.reasons : ["No warning signs found by these rules. This is not a guarantee."];
    list.append(...reasons.map(t => el("li", t)));
    box.replaceChildren(el("h3", `${data.verdict}: risk ${data.score}/100`), list);
    refresh();
  } catch (err) {
    box.className = "";
    box.replaceChildren(el("p", err.message || "Scan failed. Check that the server is running."));
  }
});

refresh();
