(function () {
  "use strict";
  var fr = document.documentElement.lang === "fr";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var num = function (v, d) { return v.toLocaleString(fr ? "fr-CA" : "en-CA", { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); };
  var pct = function (v) { return num(v, 1) + (fr ? "\u00a0%" : "%"); };
  var cash = function (v) { v = Math.round(v * 2) / 2; var d = v % 1 ? 2 : 0; return fr ? num(v, d) + "\u00a0$" : "$" + num(v, d); };

  // Menu
  var btn = $(".menu-btn"), nav = $(".nav");
  if (btn && nav) {
    var setMenu = function (open) { nav.classList.toggle("open", open); btn.setAttribute("aria-expanded", String(open)); };
    btn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); btn.focus(); } });
  }

  // Unemployment ridge (home) and chart (research)
  var raw = $("#series");
  if (raw) {
    var S = JSON.parse(raw.textContent), n = S.length;
    $$("[data-scrub]").forEach(function (box) {
      var input = $("input", box);
      var show = function (i) {
        var r = S[i];
        box.style.setProperty("--x", i / (n - 1));
        box.style.setProperty("--y", r[1] / box.dataset.max * 100);
        input.value = i;
        input.setAttribute("aria-valuetext", r[0] + (fr ? " : Québec " : ": Québec ") + pct(r[1]) + ", Ontario " + pct(r[2]));
        $$("[data-r=year]").forEach(function (e) { e.textContent = r[0]; });
        $$("[data-r=q]").forEach(function (e) { e.textContent = pct(r[1]); });
        $$("[data-r=o]").forEach(function (e) { e.textContent = pct(r[2]); });
        var gap = Math.round((r[1] - r[2]) * 10) / 10, el = $("[data-r=gap]");
        if (el) {
          var g = num(Math.abs(gap), 1);
          el.textContent = gap === 0 ? (fr ? "Les deux taux sont égaux." : "The two rates are equal.")
            : fr ? "Le taux du Québec est " + (gap > 0 ? "plus élevé" : "plus bas") + " de " + g + (Math.abs(gap) < 2 ? " point." : " points.")
            : "Québec\u2019s rate is " + g + (g === "1.0" ? " point " : " points ") + (gap > 0 ? "higher." : "lower.");
        }
      };
      input.addEventListener("input", function () { show(+input.value); });
      var at = function (e) {
        var b = box.getBoundingClientRect();
        show(Math.max(0, Math.min(n - 1, Math.round((e.clientX - b.left) / b.width * (n - 1)))));
      };
      box.addEventListener("pointermove", at);
      box.addEventListener("pointerdown", at);
      show(n - 1);
    });
  }

  // Copy a citation
  $$("[data-copy]").forEach(function (b) {
    var label = b.textContent;
    b.addEventListener("click", function () {
      var done = function (ok) {
        b.textContent = ok ? (fr ? "Copié" : "Copied") : (fr ? "Copie impossible" : "Could not copy");
        setTimeout(function () { b.textContent = label; }, 2000);
      };
      if (!navigator.clipboard) return done(false);
      navigator.clipboard.writeText(b.dataset.copy).then(function () { done(true); }, function () { done(false); });
    });
  });

  // Market lab. Demand: P = 90 + d - Q. Supply: P = 10 - s + Q. Tax t is a wedge between them.
  var lab = $("#lab");
  if (lab) {
    var X0 = 44, Y0 = 326, W = 340, H = 300, QM = 100, PM = 115;
    var px = function (q) { return X0 + q / QM * W; }, py = function (p) { return Y0 - p / PM * H; };
    var pts = function (a) { return a.map(function (c) { return px(c[0]).toFixed(1) + "," + py(c[1]).toFixed(1); }).join(" "); };
    var line = function (id, a, b) { var l = $("#" + id); l.setAttribute("x1", px(a[0])); l.setAttribute("y1", py(a[1])); l.setAttribute("x2", px(b[0])); l.setAttribute("y2", py(b[1])); };
    var K = { d: $("#kd"), s: $("#ks"), t: $("#kt") };
    var draw = function () {
      var d = +K.d.value, s = +K.s.value, t = +K.t.value;
      var a = 90 + d, c = 10 - s, Q = (a - c - t) / 2, free = (a - c) / 2, pb = a - Q, ps = pb - t, pf = a - free;
      var qd = Math.min(a, 92), qs = Math.min(92, 112 - c), s0 = Math.max(0, -c);
      line("ld", [0, a], [qd, a - qd]); line("ls", [s0, c + s0], [qs, c + qs]);
      line("gb", [0, pb], [Q, pb]); line("gs", [0, ps], [Q, ps]); line("gq", [Q, 0], [Q, pb]);
      $("#cs").setAttribute("points", pts([[0, a], [0, pb], [Q, pb]]));
      $("#ps").setAttribute("points", c >= 0 ? pts([[0, ps], [Q, ps], [0, c]]) : pts([[0, ps], [Q, ps], [s0, 0], [0, 0]]));
      $("#tx").setAttribute("points", pts([[0, pb], [Q, pb], [Q, ps], [0, ps]]));
      $("#dw").setAttribute("points", pts([[Q, pb], [free, pf], [Q, ps]]));
      $("#eq").setAttribute("cx", px(Q)); $("#eq").setAttribute("cy", py(pb));
      var put = function (id, q, p, dx, dy) { var e = $("#" + id); e.setAttribute("x", px(q) + dx); e.setAttribute("y", py(p) + dy); };
      var qt = Math.min(74, a - 14); put("td", qt, a - qt, 12, -4); put("ts", qs, c + qs, -8, -8);
      $("#ghosts").style.display = d || s ? "" : "none";
      var sg = function (v) { return v > 0 ? "+" + v : String(v).replace("-", "\u2212"); };
      $("#od").textContent = sg(d); $("#os").textContent = sg(s); $("#ot").textContent = cash(t);
      $("#vcs").textContent = cash(Q * Q / 2);
      $("#vps").textContent = cash(c >= 0 ? Q * Q / 2 : ps * Q - (Q * c + Q * Q / 2) - c * c / 2);
      $("#vtx").textContent = cash(t * Q); $("#vdw").textContent = cash(t * t / 4);
      var o = [];
      if (!d && !s && !t) o.push(fr ? "Le marché est à l\u2019équilibre : 40 unités se vendent à 50\u00a0$. Déplacez un curseur pour le perturber." : "The market is in balance: 40 units sell at $50. Move a slider to disturb it.");
      else {
        if (d) o.push(d > 0 ? (fr ? "La demande augmente : les acheteurs en veulent plus à chaque prix." : "Demand rises: buyers want more at every price.") : (fr ? "La demande baisse : les acheteurs en veulent moins à chaque prix." : "Demand falls: buyers want less at every price."));
        if (s) o.push(s > 0 ? (fr ? "L\u2019offre augmente : les vendeurs offrent plus à chaque prix." : "Supply rises: sellers offer more at every price.") : (fr ? "L\u2019offre baisse : les vendeurs offrent moins à chaque prix." : "Supply falls: sellers offer less at every price."));
        var q = num(Q, Q % 1 ? 1 : 0);
        o.push(t ? (fr ? "La taxe crée un écart : les acheteurs paient " + cash(pb) + ", les vendeurs gardent " + cash(ps) + ", et " + q + " unités se vendent au lieu de " + num(free, free % 1 ? 1 : 0) + "." : "The tax opens a gap: buyers pay " + cash(pb) + ", sellers keep " + cash(ps) + ", and " + q + " units sell instead of " + num(free, free % 1 ? 1 : 0) + ".")
          : (fr ? "Nouvel équilibre : " + q + " unités à " + cash(pb) + ", au lieu de 40 à 50\u00a0$." : "New balance: " + q + " units at " + cash(pb) + ", instead of 40 at $50."));
      }
      $("#say").textContent = o.join(" ");
    };
    ["d", "s", "t"].forEach(function (k) { K[k].addEventListener("input", draw); });
    var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
    var glide = function (to) {
      var from = [+K.d.value, +K.s.value, +K.t.value], t0 = performance.now();
      var step = function (now) {
        var u = calm ? 1 : Math.min(1, (now - t0) / 700), e = 1 - Math.pow(1 - u, 3);
        ["d", "s", "t"].forEach(function (k, i) { K[k].value = Math.round(from[i] + (to[i] - from[i]) * e); });
        draw(); if (u < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    $("#reset").addEventListener("click", function () { glide([0, 0, 0]); });
    draw();

    var Z = JSON.parse($("#quiz-data").textContent), at = 0, opts = $$(".opts button"), fb = $("#fb"), next = $("#next");
    var ask = function () {
      $("#ask").textContent = Z[at].q; fb.textContent = ""; next.hidden = true;
      opts.forEach(function (b) { b.disabled = false; b.className = ""; });
    };
    opts.forEach(function (b, i) {
      b.addEventListener("click", function () {
        var z = Z[at];
        opts.forEach(function (o, j) { o.disabled = true; if (j === z.a) o.className = "right"; });
        if (i !== z.a) b.className = "wrong";
        fb.textContent = (i === z.a ? (fr ? "Exact. " : "Correct. ") : (fr ? "Pas tout à fait. " : "Not quite. ")) + z.why;
        next.hidden = false; glide(z.to);
      });
    });
    next.addEventListener("click", function () { at = (at + 1) % Z.length; ask(); glide([0, 0, 0]); opts[0].focus(); });
    ask();
  }

  // Packing list, remembered on this device only
  var pack = $(".pack");
  if (pack) {
    var KEY = "mtlroadtrips-pack", mem = {};
    try { mem = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
    var boxes = $$("input[type=checkbox]", pack), radios = $$("input[type=radio]", pack), packed = $(".packed", pack);
    var m = new Date().getMonth(), season = mem.season || (m >= 10 || m <= 2 ? "winter" : "summer");
    var sync = function () {
      pack.dataset.s = season;
      var vis = boxes.filter(function (b) { return b.offsetParent !== null; }), done = vis.filter(function (b) { return b.checked; }).length;
      packed.textContent = done === vis.length && done ? (fr ? "Votre sac est prêt." : "Your bag is ready.") : fr ? done + " sur " + vis.length + " dans le sac" : done + " of " + vis.length + " packed";
      try { localStorage.setItem(KEY, JSON.stringify({ season: season, on: boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.id; }) })); } catch (e) {}
    };
    boxes.forEach(function (b) { b.checked = (mem.on || []).indexOf(b.id) > -1; b.addEventListener("change", sync); });
    radios.forEach(function (r) { r.checked = r.value === season; r.addEventListener("change", function () { season = r.value; sync(); }); });
    $("#unpack").addEventListener("click", function () { boxes.forEach(function (b) { b.checked = false; }); sync(); });
    sync();
  }
})();
