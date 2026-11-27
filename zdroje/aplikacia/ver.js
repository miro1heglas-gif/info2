/* Info2 – kontrola novej verzie (aplikácia otvorená v prehliadači telefónu alebo pridaná na plochu).
   Prehliadač v telefóne stránku často len obnoví z pamäte (návrat do karty, obnovenie zatvorenej karty) a novú verziu si sám nevypýta;
   GitHub Pages navyše dovoľuje držať stránku v pamäti 10 minút. Preto sa pri otvorení a pri každom návrate do karty porovná
   čas zostavenia načítanej aplikácie so súborom version.json na serveri. Ak je na serveri novšia, aplikácia sa stiahne nanovo
   a stránka sa načíta ešte raz (najviac dva pokusy, potom oznam s tlačidlom Načítať). V claude.ai a zo súboru sa kontrola nespúšťa. */
(function () {
  var BUILD = '__BUILD__', VER = '__VER__';
  window.WZ_BUILD = BUILD; window.WZ_VER = VER; window.WZ_APP = 'Info2';
  var loc = window.location, KEY = 'wz_info2_upd';
  if (!/^https?:$/.test(loc.protocol) || /claude|anthropic/i.test(loc.hostname) || !window.fetch) return;
  var base = loc.href.split('#')[0].split('?')[0].replace(/[^\/]*$/, '');
  function note() {
    if (document.getElementById('wz-upd')) return;
    var d = document.createElement('div'); d.id = 'wz-upd'; d.setAttribute('role', 'status');
    d.style.cssText = 'position:fixed;left:8px;right:8px;top:8px;z-index:99999;display:flex;align-items:center;gap:10px;padding:10px 10px 10px 14px;border-radius:4px;background:#231F20;color:#fff;border-left:3px solid #009999;font:600 15px/1.3 system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.35)';
    var s = document.createElement('span'); s.style.cssText = 'flex:1;min-width:0'; s.textContent = 'Je dostupná nová verzia aplikácie Info2.';
    var b = document.createElement('button'); b.type = 'button'; b.textContent = 'Načítať';
    b.style.cssText = 'flex:none;min-height:44px;padding:0 16px;border-radius:4px;border:0;background:#008080;color:#fff;font:700 15px system-ui,sans-serif';
    b.onclick = function () { try { sessionStorage.removeItem(KEY); } catch (e) { } refresh(function () { loc.replace(base + '?v=' + Date.now()); }); };
    d.appendChild(s); d.appendChild(b); (document.body || document.documentElement).appendChild(d);
  }
  /* stiahne súbory aplikácie znova zo servera (obíde pamäť prehliadača a zároveň ju prepíše novým obsahom) */
  function refresh(then) { var one = function (u) { return fetch(u, { cache: 'reload' }).catch(function () { }); }; Promise.all([base, base + 'index.html', base + 'manifest.json'].map(one)).then(then, then); }
  function update(b) {
    var st = null; try { st = JSON.parse(sessionStorage.getItem(KEY) || 'null'); } catch (e) { }
    var n = st && st.b === b ? st.n : 0; if (n >= 2) { note(); return; }
    try { sessionStorage.setItem(KEY, JSON.stringify({ b: b, n: n + 1 })); } catch (e) { note(); return; }
    refresh(function () { if (n === 0) loc.reload(); else loc.replace(base + '?v=' + encodeURIComponent(b)); });
  }
  var busy = false, last = 0;
  function check(force) {
    var now = Date.now(); if (busy || (!force && now - last < 20000) || navigator.onLine === false) return; busy = true; last = now;
    fetch(base + 'version.json?t=' + now, { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      busy = false; if (!j || !j.b) return;
      if (String(j.b) <= BUILD) { try { sessionStorage.removeItem(KEY); } catch (e) { } var o = document.getElementById('wz-upd'); if (o) o.remove(); return; }
      update(String(j.b));
    }).catch(function () { busy = false; });
  }
  window.WZ_CHECK = function () { check(true); };
  setTimeout(function () { check(true); }, 1500);
  window.addEventListener('pageshow', function (e) { if (e.persisted) check(true); });
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') check(false); });
  window.addEventListener('online', function () { check(false); });
})();
