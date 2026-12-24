(function () {
  "use strict";
  var fr = document.documentElement.lang === "fr";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var num = function (v, d) { return v.toLocaleString(fr ? "fr-CA" : "en-CA", { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); };
  var cash = function (v) { v = Math.round(v * 2) / 2; var d = v % 1 ? 2 : 0; return fr ? num(v, d) + "\u00a0$" : "$" + num(v, d); };

  // Menu
  var btn = $(".menu-btn"), nav = $(".nav");
  if (btn && nav) {
    var setMenu = function (open) { nav.classList.toggle("open", open); btn.setAttribute("aria-expanded", String(open)); };
    btn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); btn.focus(); } });
  }

  // Gentle reveal on open and on scroll. Items that appear together follow one another.
  if (document.documentElement.classList.contains("anim")) {
    var io = new IntersectionObserver(function (entries) {
      var k = 0;
      entries.forEach(function (e) {
        var above = e.boundingClientRect.bottom < 0;
        if (!e.isIntersecting && !above) return;
        if (!above) e.target.style.setProperty("--wait", Math.min(k++, 6) * 90 + "ms");
        e.target.classList.add("in");
        io.unobserve(e.target);
      });
    }, { threshold: 0.08, rootMargin: "0px 0px -5% 0px" });
    $$(".hero-copy > *, .portrait, .door, .contact > div, .head > *, .trip-copy > *, .sec > h2, .sec .body > p, .sec .body > .actions, .sec .body > .plain, .pub, .rows > li, .steps > li, .full > p, .lab, .pack, .deck, .meet > *").forEach(function (el) { io.observe(el); });
    window.animReady = true;
  }

  // Review deck: arrows, swipe, or left and right keys. It never moves by itself.
  $$(".deck").forEach(function (deck) {
    var cards = $$(".rev", deck), n = cards.length, cur = 0, x0 = null;
    var place = function () {
      cards.forEach(function (c, i) {
        var p = (i - cur + n) % n;
        c.dataset.p = p === n - 1 ? "out" : p;
        c.setAttribute("aria-hidden", String(p !== 0));
      });
      $(".count", deck).textContent = (cur + 1) + (fr ? " sur " : " of ") + n;
    };
    var go = function (d) { cur = (cur + d + n) % n; place(); };
    $$("[data-go]", deck).forEach(function (b) { b.addEventListener("click", function () { go(+b.dataset.go); }); });
    deck.addEventListener("keydown", function (e) { if (e.key === "ArrowRight") go(1); if (e.key === "ArrowLeft") go(-1); });
    var pile = $(".revs", deck);
    pile.addEventListener("pointerdown", function (e) { x0 = e.clientX; });
    pile.addEventListener("pointerup", function (e) { if (x0 !== null && Math.abs(e.clientX - x0) > 40) go(e.clientX < x0 ? 1 : -1); x0 = null; });
    pile.addEventListener("pointercancel", function () { x0 = null; });
    place();
  });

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
    var KEY = "mtlroadtrips-pack-2", mem = {};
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
