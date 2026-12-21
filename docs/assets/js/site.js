/* Siya’s School Furniture: menu, reveals, order list, catalogue filters, booking.
   Nothing is sold on this site. Every order and booking is sent as a WhatsApp message. */
(function () {
  'use strict';
  document.documentElement.classList.remove('no-js');
  var WA = 'https://wa.me/27817042312?text=';
  var KEY = 'siyas-order-list';
  var P = window.SIYAS_PRODUCTS || [];
  var byCode = {};
  P.forEach(function (p) { byCode[p.code] = p; });
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  /* Mobile menu */
  var mb = $('.menubtn'), mp = $('.mpanel');
  if (mb && mp) {
    $$('a', mp).forEach(function (a, i) { a.style.transitionDelay = Math.min(i * 60, 400) + 'ms'; });
    function setMenu(open) {
      mb.setAttribute('aria-expanded', open ? 'true' : 'false');
      mb.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      mp.classList.toggle('open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    }
    mb.addEventListener('click', function () { setMenu(mb.getAttribute('aria-expanded') !== 'true'); });
    $$('a', mp).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  /* Scroll reveals and tagline */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    $$('.reveal').forEach(function (el) { io.observe(el); });
    var wio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); wio.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -40% 0px' });
    $$('.tagline .w').forEach(function (w) { wio.observe(w); });
  } else {
    $$('.reveal').forEach(function (el) { el.classList.add('in'); });
    $$('.tagline .w').forEach(function (w) { w.classList.add('on'); });
  }

  /* Order list, kept in this browser only */
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  var list = load();
  function save() { try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {} render(); }
  function total() { return Object.keys(list).reduce(function (n, k) { return n + list[k]; }, 0); }
  function setQty(code, q) {
    q = Math.max(0, Math.min(9999, parseInt(q, 10) || 0));
    if (q) list[code] = q; else delete list[code];
    save();
  }

  var drawer = $('#orderlist'), olbtn = $('.olbtn'), lastFocus = null;
  function openDrawer() {
    if (!drawer) return;
    lastFocus = document.activeElement;
    drawer.classList.add('open'); drawer.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    setTimeout(function () { var c = $('.sheet .iconbtn', drawer); if (c) c.focus(); }, 50);
  }
  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove('open'); drawer.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  }
  $$('[data-open-list]').forEach(function (b) { b.addEventListener('click', openDrawer); });
  if (drawer) {
    $$('[data-close-list]', drawer).forEach(function (b) { b.addEventListener('click', closeDrawer); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && drawer.classList.contains('open')) closeDrawer(); });
  }

  function itemsHtml() {
    var codes = Object.keys(list);
    if (!codes.length) {
      return '<div class="empty"><p class="title-3" style="color:var(--ink)">Your order list is empty</p><p class="body-6" style="margin-top:8px">Add desks, chairs and tables from the catalogue, then send the list to us on WhatsApp.</p><a class="btn btn-primary btn-sm" style="margin-top:16px" href="catalogue.html">Browse the catalogue</a></div>';
    }
    return codes.map(function (c) {
      var p = byCode[c]; if (!p) return '';
      return '<div class="item"><img src="' + p.img + '" alt=""><div><p class="caption-4 muted">' + esc(c) + '</p><p class="title-3" style="font-weight:600">' + esc(p.name) + '</p>' +
        '<div class="row"><div class="qty"><button type="button" data-dec="' + c + '" aria-label="Fewer ' + esc(p.name) + '">−</button><input type="number" min="0" inputmode="numeric" value="' + list[c] + '" data-set="' + c + '" aria-label="Quantity of ' + esc(p.name) + '"><button type="button" data-inc="' + c + '" aria-label="More ' + esc(p.name) + '">+</button></div>' +
        '<button type="button" class="remove" data-remove="' + c + '">Remove</button></div></div></div>';
    }).join('');
  }

  function render() {
    var n = total();
    $$('[data-count]').forEach(function (el) { el.textContent = n; });
    if (olbtn) olbtn.classList.toggle('show', n > 0);
    var box = drawer && $('.items', drawer);
    if (box) box.innerHTML = itemsHtml();
    var form = drawer && $('form', drawer);
    if (form) form.hidden = n === 0;
    /* Product card controls */
    $$('[data-add]').forEach(function (wrap) {
      var c = wrap.getAttribute('data-add'), q = list[c] || 0;
      var add = $('.addbtn', wrap), step = $('.stepper', wrap);
      if (add) add.hidden = q > 0;
      if (step) { step.hidden = q === 0; var i = $('input', step); if (i && document.activeElement !== i) i.value = q; }
    });
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-inc],[data-dec],[data-remove],[data-addcode]');
    if (!t) return;
    if (t.hasAttribute('data-addcode')) {
      var code = t.getAttribute('data-addcode');
      var qi = t.getAttribute('data-qty-from') ? $(t.getAttribute('data-qty-from')) : null;
      setQty(code, (list[code] || 0) + (qi ? Math.max(1, parseInt(qi.value, 10) || 1) : 1));
      if (t.hasAttribute('data-open-after')) openDrawer();
      return;
    }
    if (t.hasAttribute('data-inc')) setQty(t.getAttribute('data-inc'), (list[t.getAttribute('data-inc')] || 0) + 1);
    if (t.hasAttribute('data-dec')) setQty(t.getAttribute('data-dec'), (list[t.getAttribute('data-dec')] || 0) - 1);
    if (t.hasAttribute('data-remove')) setQty(t.getAttribute('data-remove'), 0);
  });
  document.addEventListener('change', function (e) {
    var t = e.target;
    if (t.hasAttribute && t.hasAttribute('data-set')) setQty(t.getAttribute('data-set'), t.value);
  });

  function fieldError(input, msg) {
    var err = document.getElementById(input.id + '-err');
    input.setAttribute('aria-invalid', msg ? 'true' : 'false');
    if (err) err.textContent = msg || '';
    return !msg;
  }

  /* Send order list on WhatsApp */
  var of = drawer && $('form', drawer);
  if (of) {
    of.addEventListener('submit', function (e) {
      e.preventDefault();
      var school = $('#ol-school', of), town = $('#ol-town', of), how = $('input[name="ol-how"]:checked', of);
      var ok = fieldError(school, school.value.trim() ? '' : 'Enter your school or organisation.');
      ok = fieldError(town, town.value.trim() ? '' : 'Enter the town or city for delivery or collection.') && ok;
      if (!ok) { (school.value.trim() ? town : school).focus(); return; }
      var lines = ['Hello Siya’s School Furniture, I would like a quote for:'];
      Object.keys(list).forEach(function (c) { var p = byCode[c]; if (p) lines.push('- ' + list[c] + ' x ' + p.name + ' (' + c + ')'); });
      lines.push('', 'School: ' + school.value.trim(), 'Town: ' + town.value.trim(), 'Delivery or collection: ' + (how ? how.value : 'Delivery'));
      window.open(WA + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }

  /* Catalogue filters */
  var grid = $('#products');
  if (grid) {
    var cards = $$('.pcard', grid), q = $('#search'), sort = $('#sort'), shown = $('#shown'), empty = $('#noresults');
    var cat = new URLSearchParams(location.search).get('cat') || 'all';
    function apply() {
      var term = (q.value || '').trim().toLowerCase(), n = 0;
      cards.forEach(function (c) {
        var ok = (cat === 'all' || c.dataset.cat === cat) && (!term || c.dataset.text.indexOf(term) > -1);
        c.hidden = !ok; if (ok) n++;
      });
      var s = sort.value;
      cards.slice().sort(function (a, b) {
        if (s === 'name') return a.dataset.name.localeCompare(b.dataset.name);
        if (s === 'code') return a.dataset.code.localeCompare(b.dataset.code);
        return a.dataset.order - b.dataset.order;
      }).forEach(function (c) { grid.appendChild(c); });
      shown.textContent = n + (n === 1 ? ' product' : ' products');
      empty.hidden = n > 0;
      $$('.cats button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cat === cat ? 'true' : 'false'); });
    }
    $$('.cats button').forEach(function (b) {
      b.addEventListener('click', function () {
        cat = b.dataset.cat;
        var u = new URL(location.href);
        if (cat === 'all') u.searchParams.delete('cat'); else u.searchParams.set('cat', cat);
        history.replaceState(null, '', u);
        apply();
      });
    });
    q.addEventListener('input', apply); sort.addEventListener('change', apply);
    var clear = $('#clearsearch'); if (clear) clear.addEventListener('click', function () { q.value = ''; cat = 'all'; apply(); q.focus(); });
    apply();
  }

  /* Product page gallery and order */
  $$('.thumbs button').forEach(function (b) {
    b.addEventListener('click', function () {
      var main = $('.gallery .main img');
      main.src = b.dataset.src; main.alt = b.dataset.alt;
      $$('.thumbs button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    });
  });
  var pq = $('#pqty');
  if (pq) {
    var link = $('#pwa');
    function upd() {
      var v = Math.max(1, parseInt(pq.value, 10) || 1);
      var col = $('input[name="pcol"]:checked');
      link.href = WA + encodeURIComponent('Hello Siya’s School Furniture, I would like a quote for ' + v + ' x ' + link.dataset.name + ' (' + link.dataset.code + ')' + (col ? ', colour ' + col.value : '') + '.');
    }
    $$('[data-pstep]').forEach(function (b) {
      b.addEventListener('click', function () { pq.value = Math.max(1, (parseInt(pq.value, 10) || 1) + parseInt(b.dataset.pstep, 10)); upd(); });
    });
    pq.addEventListener('input', function () { upd(); $$('[data-class]').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); });
    $$('[data-class]').forEach(function (b) {
      b.setAttribute('aria-pressed', 'false');
      b.addEventListener('click', function () {
        pq.value = b.dataset.class; upd();
        $$('[data-class]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      });
    });
    $$('input[name="pcol"]').forEach(function (r) {
      r.addEventListener('change', function () {
        upd();
        var note = $('#colnote');
        if (!note) { note = document.createElement('p'); note.id = 'colnote'; note.className = 'caption-2 muted'; note.setAttribute('aria-live', 'polite'); note.style.marginTop = '8px'; $('.gallery').appendChild(note); }
        note.textContent = r.dataset.img ? '' : 'No photo of ' + r.value + ' yet. It is available to order.';
        if (!r.dataset.img) return;
        var main = $('.gallery .main img');
        main.src = r.dataset.img; main.alt = link.dataset.name + ', ' + r.value;
        $$('.thumbs button').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.src === r.dataset.img ? 'true' : 'false'); });
      });
    });
    upd();
    var want = new URLSearchParams(location.search).get('colour');
    var pick = want && $('input[name="pcol"][value="' + want.replace(/[^A-Za-z]/g, '') + '"]');
    if (pick) { pick.checked = true; pick.dispatchEvent(new Event('change')); }
  }

  /* Booking form */
  var bf = $('#bookform');
  if (bf) {
    var date = $('#b-date'), sumEl = $('#b-summary');
    var today = new Date(); today.setHours(0, 0, 0, 0);
    function iso(d) { return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
    date.min = iso(today);
    function nice(v) {
      if (!v) return '';
      var d = new Date(v + 'T00:00:00');
      return d.toLocaleDateString('en-ZA', { weekday: 'long', day: 'numeric', month: 'long' });
    }
    function summary() {
      var type = $('input[name="b-type"]:checked', bf).value, time = $('#b-time').value;
      sumEl.textContent = type + (date.value ? ', ' + nice(date.value) : '') + (time ? ' at ' + time : '');
    }
    bf.addEventListener('change', summary); summary();
    bf.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = $('#b-name'), school = $('#b-school'), time = $('#b-time');
      var dErr = '';
      if (!date.value) dErr = 'Choose a day.';
      else {
        var d = new Date(date.value + 'T00:00:00');
        if (d < today) dErr = 'Choose a day from today onwards.';
        else if (d.getDay() === 0 || d.getDay() === 6) dErr = 'We are open on weekdays. Choose Monday to Friday.';
      }
      var ok = fieldError(date, dErr);
      ok = fieldError(time, time.value ? '' : 'Choose a time.') && ok;
      ok = fieldError(name, name.value.trim() ? '' : 'Enter your name.') && ok;
      ok = fieldError(school, school.value.trim() ? '' : 'Enter your school or organisation.') && ok;
      if (!ok) { var bad = $('[aria-invalid="true"]', bf); if (bad) bad.focus(); return; }
      var type = $('input[name="b-type"]:checked', bf).value;
      var msg = ['Hello Siya’s School Furniture, I would like to book a ' + type.toLowerCase() + '.', 'Day: ' + nice(date.value), 'Time: ' + time.value, 'Name: ' + name.value.trim(), 'School: ' + school.value.trim()];
      var notes = $('#b-notes').value.trim(); if (notes) msg.push('Notes: ' + notes);
      window.open(WA + encodeURIComponent(msg.join('\n')), '_blank', 'noopener');
    });
  }

  render();
})();
