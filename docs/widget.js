/* Pickleball du Jour — widget « Le conseil du jour » pour les sites de clubs.
   Intégration :
   <div class="pbj-widget" data-lang="fr"><a href="https://pickleballdujour.fr/">Pickleball du Jour</a> : un conseil de pickleball par jour</div>
   <script src="https://pickleballdujour.fr/widget.js" async></script>
   Options : data-lang="fr|en|es", data-theme="clair|sombre". Aucun cookie, aucun traceur. */
(function () {
  var SITE = "https://pickleballdujour.fr";
  var host = (location.hostname || "site").replace(/^www\./, "").slice(0, 60);
  var TXT = {
    fr: { k: "Le conseil pickleball du jour", read: "Lire le conseil", by: "Un conseil par jour, gratuit, par", try_: "Essayez-le dès votre prochaine partie." },
    en: { k: "Pickleball tip of the day", read: "Read the tip", by: "One free tip a day from", try_: "Try it in your next game." },
    es: { k: "El consejo de pickleball del día", read: "Leer el consejo", by: "Un consejo gratis al día, por", try_: "Pruébalo en tu próximo partido." }
  };
  var CSS = ":host{all:initial;display:block}" +
    ".c{font:15px/1.5 Inter,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;max-width:440px;border-radius:14px;overflow:hidden;border:1px solid #dfe6f0;background:#fff;color:#0f1c2e;box-shadow:0 2px 10px rgba(15,28,46,.06)}" +
    ".h{background:#1f5fbf;color:#fff;padding:10px 16px;display:flex;align-items:center;gap:10px;font-weight:700;font-size:14px;letter-spacing:.01em}" +
    ".b{display:inline-block;width:14px;height:14px;border-radius:50%;background:#d6f03f;flex:none}" +
    ".d{margin-left:auto;font-weight:400;opacity:.85;font-size:12px;white-space:nowrap}" +
    ".m{padding:14px 16px 16px}" +
    ".cat{display:inline-block;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.04em;color:#0e3a78;background:#eef4fd;border-radius:999px;padding:2px 10px}" +
    ".t{font:800 19px/1.2 Archivo,Inter,system-ui,sans-serif;margin:8px 0 6px;letter-spacing:-.01em}" +
    ".s{margin:0 0 12px;color:#4a5a70}" +
    ".a{display:inline-block;background:#d6f03f;color:#0f1c2e;font-weight:700;text-decoration:none;border-radius:999px;padding:9px 18px;font-size:14px}" +
    ".a:hover{filter:brightness(.95)}" +
    ".dk .c{background:#0f1d31;color:#e9eef6;border-color:#22324a}.dk .s{color:#a9b6c8}.dk .cat{background:#122339;color:#8fb7ff}";

  function pick(D) {
    var T = new Date(), iso = T.getFullYear() + "-" + ("0" + (T.getMonth() + 1)).slice(-2) + "-" + ("0" + T.getDate()).slice(-2);
    if (D[0][4] === iso) return D[0];
    var n = Math.floor((new Date().setHours(0, 0, 0, 0) - new Date(2026, 10, 27).getTime()) / 864e5);
    return D[((n % D.length) + D.length) % D.length];
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }

  function mount(box) {
    if (box.getAttribute("data-pbj-ok")) return;
    box.setAttribute("data-pbj-ok", "1");
    var lang = ({ en: "en", es: "es" })[box.getAttribute("data-lang")] || "fr", t = TXT[lang];
    var dark = box.getAttribute("data-theme") === "sombre" || box.getAttribute("data-theme") === "dark";
    var holder = document.createElement("div");
    box.insertBefore(holder, box.firstChild);
    var root = holder.attachShadow ? holder.attachShadow({ mode: "open" }) : holder;
    var st = document.createElement("style"); st.textContent = CSS; root.appendChild(st);
    var wrap = el("div", dark ? "dk" : ""); root.appendChild(wrap);
    // La ligne de crédit d'origine (lien vers le site) reste visible sous la carte.
    box.style.cssText += ";font:13px/1.5 system-ui,sans-serif;color:#4a5a70;max-width:440px";
    var credit = box.querySelector("a[href^='" + SITE + "']");
    if (credit) credit.style.cssText += ";color:#1f5fbf;font-weight:600";
    if (holder.nextSibling && holder.nextSibling.nodeType === 1) holder.nextSibling.style.marginTop = "6px";
    else holder.style.marginBottom = "6px";

    fetch(SITE + "/widget/conseils-" + lang + ".json").then(function (r) { return r.json(); }).then(function (D) {
      var x = pick(D), url = SITE + x[0] + "?utm_source=widget-" + encodeURIComponent(host);
      var c = el("div", "c"), h = el("div", "h"), m = el("div", "m");
      h.appendChild(el("span", "b")); h.appendChild(el("span", "", t.k));
      var dd = new Date().toLocaleDateString(({ fr: "fr-FR", es: "es-ES" })[lang] || "en-GB", { day: "numeric", month: "long" });
      h.appendChild(el("span", "d", dd));
      m.appendChild(el("span", "cat", x[1]));
      m.appendChild(el("div", "t", x[2]));
      m.appendChild(el("p", "s", x[3]));
      var a = el("a", "a", t.read + " →"); a.href = url; a.target = "_blank"; a.rel = "noopener";
      m.appendChild(a);
      c.appendChild(h); c.appendChild(m); wrap.appendChild(c);
    }).catch(function () { holder.remove(); });
  }
  function run() { var L = document.querySelectorAll(".pbj-widget"); for (var i = 0; i < L.length; i++) mount(L[i]); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
