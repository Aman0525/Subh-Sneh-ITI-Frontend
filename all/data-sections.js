/*
 * Subh Sneh ITI - sections filled from spreadsheet files in /data/.
 *
 * A page marks an element with  data-csv="data/<file>.csv"  and  data-render="<name>".
 * When that CSV (on the server) has rows, the element is filled and shown; when it is empty, it stays hidden.
 * Staff update the CSV files (Excel -> Save As -> "CSV UTF-8") and upload them to /data/ - no rebuild needed.
 * Every value from a CSV is escaped before it is shown.
 */
(function () {
    'use strict';
    var ORDER = ['Fitter', 'Electrician', 'Sewing Technology', 'COPA'];
    var COLOR = { 'Fitter': '#257de0', 'Electrician': '#f47230', 'Sewing Technology': '#00b894', 'COPA': '#f2a600' };

    function esc(v) {
        return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) {
            return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
        });
    }

    function parseCSV(text) {
        var rows = [], row = [], field = '', q = false, i, c;
        text = String(text || '').replace(/^﻿/, '');
        for (i = 0; i < text.length; i++) {
            c = text[i];
            if (q) {
                if (c === '"') { if (text[i + 1] === '"') { field += '"'; i++; } else { q = false; } } else { field += c; }
            } else if (c === '"') { q = true; }
            else if (c === ',') { row.push(field); field = ''; }
            else if (c === '\n' || c === '\r') {
                if (c === '\r' && text[i + 1] === '\n') i++;
                row.push(field); rows.push(row); row = []; field = '';
            } else { field += c; }
        }
        if (field !== '' || row.length) { row.push(field); rows.push(row); }
        if (!rows.length) return [];
        var head = rows[0].map(function (h) { return h.trim().toLowerCase(); });
        return rows.slice(1).map(function (r) {
            var o = {};
            head.forEach(function (h, k) { o[h] = (r[k] || '').trim(); });
            return o;
        }).filter(function (o) { return Object.keys(o).some(function (k) { return o[k]; }); });
    }

    function load(url) {
        if (!window.fetch || location.protocol === 'file:') return Promise.resolve(null);
        return fetch(url + (url.indexOf('?') > -1 ? '&' : '?') + 'v=' + Date.now(), { cache: 'no-store' })
            .then(function (r) { return r.ok ? r.text() : ''; })
            .then(parseCSV)
            .catch(function () { return null; });
    }

    function trade(t) {
        var s = String(t || '').toLowerCase();
        if (s.indexOf('fit') === 0) return 'Fitter';
        if (s.indexOf('elec') === 0) return 'Electrician';
        if (s.indexOf('sew') === 0 || s.indexOf('silai') > -1) return 'Sewing Technology';
        if (s.indexOf('copa') > -1 || s.indexOf('computer') > -1) return 'COPA';
        return t || '';
    }

    function photo(folder, file) {
        file = String(file || '').trim();
        return /^[\w\-. ()]+\.(jpe?g|png|webp|avif)$/i.test(file) ? folder + encodeURIComponent(file) : '';
    }

    function logoFor(company) {
        var c = String(company || '').toLowerCase(), list = window.SS_LOGOS || [];
        for (var i = 0; i < list.length; i++) {
            for (var k = 0; k < list[i].k.length; k++) { if (list[i].k[k] && c.indexOf(list[i].k[k]) > -1) return list[i].s; }
        }
        return '';
    }

    function nice(raw) {
        var p = Math.pow(10, Math.floor(Math.log10(Math.max(raw, 1)))), m = [1, 2, 5, 10];
        for (var i = 0; i < m.length; i++) { if (raw <= m[i] * p) return m[i] * p; }
        return 10 * p;
    }

    function cleanPlacements(rows) {
        return rows.map(function (r) {
            return { year: (r.year || '').replace(/\D/g, '').slice(0, 4), name: r.name || '', trade: trade(r.trade), company: r.company || '', city: r.city || '', type: r.type || 'Job' };
        }).filter(function (r) { return r.name && r.year; });
    }

    /* ---------- placement chart: stacked columns, 2px gaps, rounded data-ends, hairline grid ---------- */
    function chartHTML(rows) {
        var years = [], trades = ORDER.filter(function (t) { return rows.some(function (r) { return r.trade === t; }); });
        rows.forEach(function (r) { var y = parseInt(r.year, 10); if (!isNaN(y) && years.indexOf(y) < 0) years.push(y); });
        years.sort(function (a, b) { return a - b; });
        if (!years.length || !trades.length) return '';
        var cnt = {}, tot = {}, max = 0;
        years.forEach(function (y) {
            tot[y] = 0;
            trades.forEach(function (t) {
                var n = rows.filter(function (r) { return r.year === String(y) && r.trade === t; }).length;
                cnt[y + '|' + t] = n; tot[y] += n;
            });
            max = Math.max(max, tot[y]);
        });
        var step = nice(max / 4), top = Math.max(step, Math.ceil(max / step) * step);
        var W = 720, H = 330, L = 46, R = 12, T = 30, B = 34, pw = W - L - R, ph = H - T - B, band = pw / years.length, bw = Math.min(24, band * 0.45), base = T + ph;
        var s = '<svg class="pc-svg w-full h-auto" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Trainees placed each year, by trade" font-family="system-ui, -apple-system, Segoe UI, sans-serif">';
        for (var v = 0; v <= top; v += step) {
            var gy = (base - v / top * ph).toFixed(1);
            s += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + gy + '" y2="' + gy + '" stroke="' + (v === 0 ? '#c2c2c2' : '#e7e7e7') + '" stroke-width="1"/>';
            s += '<text x="' + (L - 8) + '" y="' + (+gy + 4).toFixed(1) + '" text-anchor="end" font-size="12" fill="#666666" style="font-variant-numeric:tabular-nums">' + v.toLocaleString('en-IN') + '</text>';
        }
        years.forEach(function (yr, i) {
            var cx = L + band * (i + 0.5), x = cx - bw / 2, cum = 0, parts = [];
            var segs = trades.filter(function (t) { return cnt[yr + '|' + t] > 0; });
            s += '<g class="pc-col">';
            segs.forEach(function (t, k) {
                var val = cnt[yr + '|' + t], hgt = val / top * ph, y0 = base - cum - hgt, isTop = k === segs.length - 1;
                var gap = isTop ? 0 : Math.min(2, hgt / 2), ys = y0 + gap, hs = Math.max(hgt - gap, 0.5);
                if (isTop && hs > 4) {
                    var r = 4;
                    s += '<path d="M' + x.toFixed(1) + ',' + (ys + hs).toFixed(1) + ' V' + (ys + r).toFixed(1) + ' Q' + x.toFixed(1) + ',' + ys.toFixed(1) + ' ' + (x + r).toFixed(1) + ',' + ys.toFixed(1) +
                        ' H' + (x + bw - r).toFixed(1) + ' Q' + (x + bw).toFixed(1) + ',' + ys.toFixed(1) + ' ' + (x + bw).toFixed(1) + ',' + (ys + r).toFixed(1) + ' V' + (ys + hs).toFixed(1) + ' Z" fill="' + COLOR[t] + '"/>';
                } else {
                    s += '<rect x="' + x.toFixed(1) + '" y="' + ys.toFixed(1) + '" width="' + bw.toFixed(1) + '" height="' + hs.toFixed(1) + '" fill="' + COLOR[t] + '"/>';
                }
                cum += hgt; parts.push({ t: t, v: val, c: COLOR[t] });
            });
            s += '</g>';
            s += '<text x="' + cx.toFixed(1) + '" y="' + (base - cum - 8).toFixed(1) + '" text-anchor="middle" font-size="13" font-weight="700" fill="#191919">' + tot[yr].toLocaleString('en-IN') + '</text>';
            s += '<text x="' + cx.toFixed(1) + '" y="' + (base + 22).toFixed(1) + '" text-anchor="middle" font-size="12" fill="#666666">' + yr + '</text>';
            var label = yr + ': ' + tot[yr] + ' placed. ' + parts.map(function (p) { return p.t + ' ' + p.v; }).join(', ');
            s += '<rect class="pc-hit" x="' + (cx - band / 2).toFixed(1) + '" y="' + (T - 20) + '" width="' + band.toFixed(1) + '" height="' + (ph + 20) + '" fill="transparent" tabindex="0" role="button" aria-label="' + esc(label) + '" data-b="' + esc(JSON.stringify({ year: yr, total: tot[yr], parts: parts })) + '"/>';
        });
        s += '</svg>';
        var legend = trades.map(function (t) { return '<li class="flex items-center gap-2"><span class="w-3 h-3 rounded-sm" style="background:' + COLOR[t] + '"></span>' + t + '</li>'; }).join('');
        var thead = trades.map(function (t) { return '<th class="py-2 pr-4 font-semibold">' + t + '</th>'; }).join('');
        var tbody = years.map(function (yr) {
            return '<tr class="border-t border-gray-100"><th scope="row" class="py-2 pr-4 font-semibold">' + yr + '</th>' +
                trades.map(function (t) { return '<td class="py-2 pr-4 tabular-nums">' + cnt[yr + '|' + t] + '</td>'; }).join('') +
                '<td class="py-2 font-bold tabular-nums">' + tot[yr] + '</td></tr>';
        }).join('');
        var sans = "font-family:system-ui,-apple-system,'Segoe UI',sans-serif";
        return '<div class="bg-white rounded-2xl shadow-xl p-5 md:p-8">' +
            '<div class="flex flex-wrap items-baseline justify-between gap-3 mb-4"><h3 class="text-xl md:text-2xl font-extrabold text-gray-900">Trainees placed each year, by trade</h3>' +
            '<ul class="flex flex-wrap gap-x-5 gap-y-2 text-sm text-gray-700" style="' + sans + '">' + legend + '</ul></div>' +
            '<div class="pc-chart relative">' + s + '<div class="pc-tip" hidden></div></div>' +
            '<details class="mt-4 text-sm" style="' + sans + '"><summary class="cursor-pointer font-semibold text-blue-800">View as table</summary>' +
            '<div class="overflow-x-auto mt-3"><table class="min-w-full text-left"><thead><tr class="text-gray-500"><th class="py-2 pr-4 font-semibold">Year</th>' + thead +
            '<th class="py-2 font-semibold">Total</th></tr></thead><tbody>' + tbody + '</tbody></table></div></details></div>';
    }

    function wireChart(root) {
        Array.prototype.forEach.call(root.querySelectorAll('.pc-chart'), function (wrap) {
            if (wrap.getAttribute('data-wired')) return;
            wrap.setAttribute('data-wired', '1');
            var tip = wrap.querySelector('.pc-tip'), svg = wrap.querySelector('svg');
            var hits = svg.querySelectorAll('.pc-hit'), cols = svg.querySelectorAll('.pc-col');
            function show(hit, px, py) {
                var d = JSON.parse(hit.getAttribute('data-b'));
                while (tip.firstChild) tip.removeChild(tip.firstChild);
                var t = document.createElement('p'); t.className = 'pc-tip-total'; t.textContent = d.total + ' placed'; tip.appendChild(t);
                var y = document.createElement('p'); y.className = 'pc-tip-year'; y.textContent = d.year; tip.appendChild(y);
                d.parts.forEach(function (p) {
                    var row = document.createElement('p'); row.className = 'pc-tip-row';
                    var k = document.createElement('span'); k.className = 'pc-key'; k.style.background = p.c;
                    var v = document.createElement('strong'); v.textContent = p.v;
                    var n = document.createElement('span'); n.textContent = ' ' + p.t;
                    row.appendChild(k); row.appendChild(v); row.appendChild(n); tip.appendChild(row);
                });
                var box = wrap.getBoundingClientRect();
                tip.hidden = false;
                tip.style.left = Math.min(Math.max(px - box.left + 12, 0), box.width - tip.offsetWidth) + 'px';
                tip.style.top = Math.max(py - box.top - tip.offsetHeight - 12, 0) + 'px';
                svg.classList.add('is-hover');
                for (var i = 0; i < hits.length; i++) cols[i].classList.toggle('is-active', hits[i] === hit);
            }
            function hide() { tip.hidden = true; svg.classList.remove('is-hover'); }
            Array.prototype.forEach.call(hits, function (hit) {
                hit.addEventListener('pointermove', function (e) { show(hit, e.clientX, e.clientY); });
                hit.addEventListener('pointerleave', hide);
                hit.addEventListener('focus', function () { var r = hit.getBoundingClientRect(); show(hit, r.left + r.width / 2, r.top + 40); });
                hit.addEventListener('blur', hide);
            });
        });
    }

    /* ---------- placement list with search, year and trade filters ---------- */
    function statTile(n, l, i) {
        return '<div class="bg-white shadow-xl border-b-4 border-red-600 rounded-2xl p-5 md:p-6 text-center"><p class="text-3xl md:text-5xl font-extrabold text-blue-900">' + n +
            '</p><p class="mt-1 text-xs md:text-sm uppercase tracking-wider text-gray-500">' + l + '</p></div>';
    }

    function statsHTML(rows) {
        var years = {}, companies = {}, appr = 0;
        rows.forEach(function (r) { years[r.year] = 1; if (r.company) companies[r.company.toLowerCase()] = 1; if (/^appr/i.test(r.type)) appr++; });
        return '<div class="grid grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6">' + statTile(rows.length.toLocaleString('en-IN'), 'Trainees placed') +
            statTile(Object.keys(years).length, 'Years') + statTile(Object.keys(companies).length, 'Companies') + statTile(appr, 'Apprenticeships') + '</div>';
    }

    function listHTML(rows) {
        var years = [], trades = ORDER.filter(function (t) { return rows.some(function (r) { return r.trade === t; }); });
        rows.forEach(function (r) { if (years.indexOf(r.year) < 0) years.push(r.year); });
        years.sort().reverse();
        var sorted = rows.slice().sort(function (a, b) { return (b.year + b.trade + b.name).localeCompare(a.year + a.trade + a.name); });
        var trs = sorted.map(function (r) {
            var logo = logoFor(r.company), isAppr = /^appr/i.test(r.type);
            var logoHtml = logo ? '<img src="' + esc(logo) + '" alt="" loading="lazy" class="w-8 h-8 object-contain rounded bg-white border border-gray-100 p-0.5 flex-shrink-0">'
                : '<span class="w-8 h-8 rounded bg-blue-50 text-blue-700 flex items-center justify-center flex-shrink-0 text-xs font-bold">' + esc((r.company || '?').charAt(0).toUpperCase()) + '</span>';
            var search = esc([r.name, r.company, r.city, r.trade].join(' ').toLowerCase());
            return '<tr class="pr-row block md:table-row bg-white md:bg-transparent rounded-xl shadow-sm md:shadow-none mb-3 md:mb-0 p-4 md:p-0 border-b border-gray-100" data-y="' + esc(r.year) + '" data-t="' + esc(r.trade) + '" data-s="' + search + '">' +
                '<td class="block md:table-cell md:px-4 md:py-3 font-extrabold text-gray-900">' + esc(r.name) + '</td>' +
                '<td class="block md:table-cell md:px-4 md:py-1 text-sm md:text-base text-gray-700"><span class="inline-block w-2.5 h-2.5 rounded-full mr-2 align-middle" style="background:' + (COLOR[r.trade] || '#999') + '"></span>' + esc(r.trade) + '</td>' +
                '<td class="block md:table-cell md:px-4 md:py-3 mt-2 md:mt-0"><span class="flex items-center gap-2 font-semibold text-gray-800">' + logoHtml + esc(r.company) + '</span></td>' +
                '<td class="inline-block md:table-cell md:px-4 md:py-3 text-sm text-gray-600 mt-2 md:mt-0 mr-3">' + esc(r.city) + '</td>' +
                '<td class="inline-block md:table-cell md:px-4 md:py-3 text-sm text-gray-600 mr-3 tabular-nums">' + esc(r.year) + '</td>' +
                '<td class="inline-block md:table-cell md:px-4 md:py-3"><span class="inline-block text-xs font-bold px-2 py-0.5 rounded-full ' + (isAppr ? 'bg-yellow-100 text-yellow-800' : 'bg-green-100 text-green-800') + '">' + esc(r.type || 'Job') + '</span></td></tr>';
        }).join('');
        var chips = ['all'].concat(trades).map(function (t) {
            return '<button type="button" data-trade-chip="' + esc(t) + '" aria-pressed="' + (t === 'all') + '" class="px-4 py-2 rounded-full text-sm font-bold border border-gray-200 bg-white text-blue-900 aria-pressed:bg-blue-900 aria-pressed:text-white aria-pressed:border-blue-900 transition">' + (t === 'all' ? 'All trades' : esc(t)) + '</button>';
        }).join('');
        var opts = '<option value="all">All years</option>' + years.map(function (y) { return '<option value="' + esc(y) + '">' + esc(y) + '</option>'; }).join('');
        return '<div class="flex flex-col md:flex-row md:items-center gap-3 mb-4"><label class="relative flex-1"><span class="sr-only">Search by name, company or city</span>' +
            '<span class="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400"><svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg></span>' +
            '<input data-pr="q" type="search" placeholder="Search name, company or city" class="w-full pl-11 pr-4 py-3 rounded-xl border border-gray-200 bg-white shadow-sm focus:outline-none focus:ring-4 focus:ring-blue-200"></label>' +
            '<label><span class="sr-only">Year</span><select data-pr="year" class="w-full md:w-auto px-4 py-3 rounded-xl border border-gray-200 bg-white shadow-sm font-semibold">' + opts + '</select></label></div>' +
            '<div class="flex flex-wrap gap-2 mb-6">' + chips + '</div><p data-pr="count" class="text-sm text-gray-500 mb-3" aria-live="polite"></p>' +
            '<div class="md:bg-white md:rounded-2xl md:shadow-xl md:overflow-hidden"><table class="w-full text-left"><thead class="hidden md:table-header-group bg-blue-900 text-white"><tr>' +
            '<th class="px-4 py-3">Name</th><th class="px-4 py-3">Trade</th><th class="px-4 py-3">Company</th><th class="px-4 py-3">City</th><th class="px-4 py-3">Year</th><th class="px-4 py-3">Type</th></tr></thead>' +
            '<tbody class="block md:table-row-group">' + trs + '</tbody></table></div>' +
            '<div class="text-center mt-6"><button data-pr="more" type="button" class="inline-flex items-center gap-2 bg-blue-800 text-white font-bold px-6 py-3 rounded-xl shadow hover:bg-blue-900 transition">Show more</button></div>' +
            '<p class="text-sm text-gray-500 mt-6">Trainees are listed with the institute&rsquo;s permission. List maintained by the Subh Sneh ITI placement cell.</p>';
    }

    function wireList(root) {
        var q = root.querySelector('[data-pr="q"]');
        if (!q || q.getAttribute('data-wired')) return;
        q.setAttribute('data-wired', '1');
        var ys = root.querySelector('[data-pr="year"]'), more = root.querySelector('[data-pr="more"]'), count = root.querySelector('[data-pr="count"]');
        var rows = Array.prototype.slice.call(root.querySelectorAll('tr[data-y]'));
        var chips = Array.prototype.slice.call(root.querySelectorAll('[data-trade-chip]')), tradeSel = 'all', limit = 40;
        function apply(reset) {
            if (reset) limit = 40;
            var term = q.value.trim().toLowerCase(), yr = ys.value, shown = 0, matched = 0;
            rows.forEach(function (r) {
                var ok = (yr === 'all' || r.getAttribute('data-y') === yr) && (tradeSel === 'all' || r.getAttribute('data-t') === tradeSel) && (!term || r.getAttribute('data-s').indexOf(term) > -1);
                if (ok) matched++;
                var vis = ok && matched <= limit; r.hidden = !vis; if (vis) shown++;
            });
            count.textContent = 'Showing ' + shown + ' of ' + matched + (matched === 1 ? ' trainee' : ' trainees');
            more.hidden = matched <= limit;
        }
        q.addEventListener('input', function () { apply(true); });
        ys.addEventListener('change', function () { apply(true); });
        chips.forEach(function (c) {
            c.addEventListener('click', function () {
                tradeSel = c.getAttribute('data-trade-chip');
                chips.forEach(function (o) { o.setAttribute('aria-pressed', o === c ? 'true' : 'false'); });
                apply(true);
            });
        });
        more.addEventListener('click', function () { limit += 40; apply(false); });
        apply(true);
    }

    /* ---------- renderers ---------- */
    var R = {};

    R.record = function (el, rows) {
        rows = cleanPlacements(rows);
        if (!rows.length) return false;
        var g = function (id) { return document.getElementById(id); };
        if (g('pr-stats')) g('pr-stats').innerHTML = statsHTML(rows);
        if (g('pr-chart-wrap')) { g('pr-chart-wrap').innerHTML = chartHTML(rows); wireChart(g('pr-chart-wrap')); }
        if (g('pr-listblock')) { g('pr-listblock').innerHTML = listHTML(rows); g('pr-listblock').hidden = false; wireList(g('pr-listblock')); }
        if (g('pr-empty')) g('pr-empty').hidden = true;
        return true;
    };

    R.summary = function (el, rows) {
        rows = cleanPlacements(rows);
        if (!rows.length) return false;
        var box = el.querySelector('[data-target]');
        box.innerHTML = chartHTML(rows);
        wireChart(box);
        return true;
    };

    // Success stories (homepage). Columns: name, trade, year, company, quote, photo. Same markup as _src/home_sections.py.
    R.stories = function (el, rows) {
        var track = el.querySelector('[data-target]') || el.querySelector('#success-track');
        rows = rows.filter(function (r) { return r.name; });
        if (!track || !rows.length) return false;
        track.innerHTML = rows.map(function (r) {
            var src = photo('image/students/', r.photo);
            var initials = r.name.split(/\s+/).slice(0, 2).map(function (p) { return p.charAt(0); }).join('').toUpperCase();
            var pic = src ? '<img src="' + esc(src) + '" alt="' + esc(r.name) + '" loading="lazy" class="w-full h-full object-cover">'
                : '<span class="text-xl font-extrabold text-white">' + esc(initials) + '</span>';
            var meta = [r.trade ? trade(r.trade) : '', r.year].filter(Boolean).map(esc).join(' &middot; ');
            return '<figure data-story class="snap-start flex-shrink-0 w-[82vw] sm:w-80 relative bg-white rounded-3xl shadow-md border-t-4 border-blue-800 p-6 flex flex-col">' +
                '<span class="absolute right-5 top-1 text-7xl leading-none font-extrabold text-blue-900/10 select-none" aria-hidden="true">&ldquo;</span>' +
                (r.quote ? '<blockquote class="relative text-gray-700 italic leading-relaxed">&ldquo;' + esc(r.quote) + '&rdquo;</blockquote>' : '') +
                '<figcaption class="flex items-center gap-3 mt-auto pt-5"><span class="w-14 h-14 flex-shrink-0 rounded-full overflow-hidden ring-4 ring-blue-100 bg-gradient-to-br from-blue-600 to-blue-900 flex items-center justify-center">' + pic + '</span>' +
                '<span class="min-w-0"><span class="block font-extrabold text-gray-900">' + esc(r.name) + '</span>' +
                (meta ? '<span class="block text-sm font-semibold text-red-600">' + meta + '</span>' : '') +
                (r.company ? '<span class="block text-sm text-gray-600">Placed at <strong class="text-blue-900">' + esc(r.company) + '</strong></span>' : '') +
                '</span></figcaption></figure>';
        }).join('');
        return true;
    };

    R.faculty = function (el, rows) {
        var box = el.querySelector('[data-target]');
        rows = rows.filter(function (r) { return r.name; });
        if (!box || !rows.length) return false;
        box.innerHTML = rows.map(function (r) {
            var src = photo('image/faculty/', r.photo);
            var initials = r.name.split(/\s+/).map(function (p) { return p.charAt(0); }).join('').slice(0, 2).toUpperCase();
            var pic = src ? '<img src="' + esc(src) + '" alt="' + esc(r.name) + '" loading="lazy" class="w-full h-full object-cover">'
                : '<span class="text-3xl font-extrabold text-white">' + esc(initials) + '</span>';
            var exp = r.experience ? esc(r.experience) + (/^\d+$/.test(r.experience) ? ' years of experience' : '') : '';
            return '<article class="group bg-white rounded-2xl shadow-md hover:shadow-2xl p-6 text-center hover:-translate-y-1 transition duration-300">' +
                '<div class="mx-auto w-28 h-28 rounded-full overflow-hidden ring-4 ring-blue-100 bg-gradient-to-br from-blue-600 to-blue-900 flex items-center justify-center mb-4">' + pic + '</div>' +
                '<h3 class="text-xl font-extrabold text-gray-900">' + esc(r.name) + '</h3>' +
                (r.designation ? '<p class="text-red-600 font-semibold">' + esc(r.designation) + '</p>' : '') +
                (r.trade ? '<p class="mt-2 inline-block bg-blue-50 text-blue-800 text-sm font-bold px-3 py-1 rounded-full">' + esc(trade(r.trade)) + '</p>' : '') +
                (r.qualification ? '<p class="mt-3 text-gray-700">' + esc(r.qualification) + '</p>' : '') +
                (exp ? '<p class="text-sm text-gray-500 mt-1">' + exp + '</p>' : '') + '</article>';
        }).join('');
        return true;
    };

    R.reviews = function (el, rows) {
        var box = el.querySelector('[data-target]');
        rows = rows.filter(function (r) { return r.name && r.review; });
        if (!box || !rows.length) return false;
        box.innerHTML = rows.map(function (r) {
            var n = Math.max(0, Math.min(5, parseInt(r.rating, 10) || 0));
            var stars = n ? '<p class="text-yellow-500 text-xl tracking-wide" aria-label="' + n + ' out of 5 stars">' + '&#9733;'.repeat(n) + '<span class="text-gray-300">' + '&#9733;'.repeat(5 - n) + '</span></p>' : '';
            var meta = [r.source, r.date].filter(Boolean).join(' · ');
            return '<figure class="bg-white rounded-2xl shadow-md p-6 border-t-4 border-blue-800">' + stars +
                '<blockquote class="mt-3 text-gray-700 leading-relaxed">&ldquo;' + esc(r.review) + '&rdquo;</blockquote>' +
                '<figcaption class="mt-4 font-bold text-gray-900">' + esc(r.name) + (meta ? '<span class="block text-sm font-normal text-gray-500">' + esc(meta) + '</span>' : '') + '</figcaption></figure>';
        }).join('');
        return true;
    };


    function safeHref(v) {
        v = String(v || '').trim();
        return /^(https?:\/\/|[\w\-./#?=&%]+$)/i.test(v) && !/^\s*(javascript|data|vbscript):/i.test(v) ? v : '';
    }

    var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    var TAG = { admission: 'bg-red-50 text-red-700', placement: 'bg-green-50 text-green-800', scholarship: 'bg-amber-50 text-amber-800',
        exam: 'bg-blue-50 text-blue-800', result: 'bg-purple-50 text-purple-800', event: 'bg-sky-50 text-sky-800' };
    var ARROW = '<svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M14 5l7 7m0 0l-7 7m7-7H3"/></svg>';

    // Notice board (homepage). Columns: date (YYYY-MM-DD), title, details, link, tag. Same markup as _src/home_sections.py.
    R.notices = function (el, rows) {
        var box = el.querySelector('[data-target]'), empty = el.querySelector('[data-empty]');
        if (!box) return false;
        rows = rows.filter(function (r) { return r.title; }).sort(function (a, b) { return (b.date || '').localeCompare(a.date || ''); }).slice(0, 6);
        var now = Date.now();
        box.innerHTML = rows.map(function (r) {
            var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(r.date || ''), day = '', mon = esc(r.date || ''), isNew = false;
            if (m) {
                day = m[3]; mon = MONTHS[+m[2] - 1] + ' ' + m[1];
                var age = (now - new Date(+m[1], +m[2] - 1, +m[3]).getTime()) / 864e5;
                isNew = age >= 0 && age <= 30;
            }
            var tag = r.tag ? '<span class="text-xs font-bold uppercase tracking-wider px-2 py-0.5 rounded-full ' + (TAG[r.tag.toLowerCase()] || 'bg-gray-100 text-gray-700') + '">' + esc(r.tag) + '</span>' : '';
            var badge = isNew ? '<span class="inline-flex items-center gap-1 text-xs font-extrabold uppercase tracking-wider px-2 py-0.5 rounded-full bg-red-600 text-white"><span class="w-1.5 h-1.5 rounded-full bg-white animate-pulse" aria-hidden="true"></span>New</span>' : '';
            var href = safeHref(r.link);
            return '<li class="flex gap-4 p-4 md:p-5 rounded-2xl bg-white border border-gray-100 shadow-sm hover:shadow-lg hover:border-blue-200 transition">' +
                '<span class="flex-shrink-0 w-16 md:w-20 rounded-xl bg-gradient-to-br from-blue-700 to-blue-950 text-white text-center py-2 leading-tight self-start"><span class="block text-2xl font-extrabold">' + day + '</span><span class="block text-xs uppercase tracking-wide">' + mon + '</span></span>' +
                '<div class="min-w-0"><div class="flex flex-wrap items-center gap-2 mb-1">' + tag + badge + '</div>' +
                '<h3 class="font-extrabold text-gray-900 text-lg leading-snug">' + esc(r.title) + '</h3>' +
                (r.details ? '<p class="text-gray-600 mt-1">' + esc(r.details) + '</p>' : '') +
                (href ? '<a href="' + esc(href) + '" class="inline-flex items-center gap-1 mt-2 py-1 text-sm font-bold text-blue-800 hover:text-red-600">Read more<span class="sr-only">: ' + esc(r.title) + '</span> ' + ARROW + '</a>' : '') +
                '</div></li>';
        }).join('');
        if (empty) empty.hidden = rows.length > 0;
        return true;
    };

    // Toppers (results page). Columns: year, name, trade, percentage, rank, photo (file in image/students/).
    R.toppers = function (el, rows) {
        var box = el.querySelector('[data-target]');
        rows = rows.filter(function (r) { return r.name; });
        if (!box || !rows.length) return false;
        var years = [];
        rows.forEach(function (r) { if (years.indexOf(r.year) < 0) years.push(r.year); });
        years.sort().reverse();
        var MEDAL = { '1': 'from-yellow-300 to-amber-500 text-amber-950', '2': 'from-gray-200 to-gray-400 text-gray-900', '3': 'from-orange-300 to-orange-600 text-orange-950' };
        box.innerHTML = years.map(function (y) {
            var list = rows.filter(function (r) { return r.year === y; }).sort(function (a, b) { return (parseInt(a.rank, 10) || 99) - (parseInt(b.rank, 10) || 99); });
            return '<div class="mb-12"><h3 class="text-2xl font-extrabold text-gray-900 mb-5">' + (y ? 'Batch ' + esc(y) : 'Toppers') + '</h3>' +
                '<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">' + list.map(function (r) {
                    var src = photo('image/students/', r.photo);
                    var initials = r.name.split(/\s+/).map(function (p) { return p.charAt(0); }).join('').slice(0, 2).toUpperCase();
                    var pic = src ? '<img src="' + esc(src) + '" alt="' + esc(r.name) + '" loading="lazy" class="w-full h-full object-cover">' : '<span class="text-3xl font-extrabold text-white">' + esc(initials) + '</span>';
                    var rank = parseInt(r.rank, 10);
                    var medal = rank ? '<span class="absolute -top-2 -right-2 w-11 h-11 rounded-full bg-gradient-to-br ' + (MEDAL[String(rank)] || 'from-blue-500 to-blue-800 text-white') + ' font-extrabold flex items-center justify-center shadow-lg ring-4 ring-white">#' + rank + '</span>' : '';
                    var pct = r.percentage ? esc(r.percentage) + (/^[\d.]+$/.test(r.percentage) ? '%' : '') : '';
                    return '<article class="group bg-white rounded-2xl shadow-md hover:shadow-2xl p-6 text-center hover:-translate-y-1 transition duration-300">' +
                        '<div class="relative mx-auto w-28 h-28 mb-4"><div class="w-full h-full rounded-full overflow-hidden ring-4 ring-blue-100 bg-gradient-to-br from-blue-600 to-blue-900 flex items-center justify-center">' + pic + '</div>' + medal + '</div>' +
                        '<h4 class="text-xl font-extrabold text-gray-900">' + esc(r.name) + '</h4>' +
                        (r.trade ? '<p class="mt-2 inline-block bg-blue-50 text-blue-800 text-sm font-bold px-3 py-1 rounded-full">' + esc(trade(r.trade)) + '</p>' : '') +
                        (pct ? '<p class="mt-3 text-3xl font-extrabold text-red-600">' + pct + '</p>' : '') + '</article>';
                }).join('') + '</div></div>';
        }).join('');
        return true;
    };

    function start() {
        wireChart(document);
        Array.prototype.forEach.call(document.querySelectorAll('[data-pr="q"]'), function (q) { wireList(q.closest('#pr-listblock') || document); });
        Array.prototype.forEach.call(document.querySelectorAll('[data-csv][data-render]'), function (el) {
            load(el.getAttribute('data-csv')).then(function (rows) {
                if (!rows) return;
                if (!rows.length && !el.hasAttribute('data-allow-empty')) return;
                var fn = R[el.getAttribute('data-render')];
                if (fn && fn(el, rows) !== false) el.hidden = false;
            });
        });
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
