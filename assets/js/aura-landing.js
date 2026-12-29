(function () {
  // Randul cu termenul ofertei dispare dupa data fixa.
  document.querySelectorAll('[data-deadline]').forEach(function (x) {
    if (Date.now() > Date.parse(x.dataset.deadline)) x.hidden = true;
  });

  // Formular: valideaza; fara destinatie (action) nu trimite si nu pastreaza nimic.
  document.querySelectorAll('.co-form form').forEach(function (f) {
    document.addEventListener('submit', function (e) {
      if (e.target !== f) return;
      var first = null;
      f.querySelectorAll('input[data-err]').forEach(function (i) {
        var v = i.value.trim();
        var ok = i.name === 'tel' ? v.replace(/\D/g, '').length >= (+i.dataset.min || 9) : v.length >= +i.dataset.min;
        i.setAttribute('aria-invalid', ok ? 'false' : 'true');
        var m = document.getElementById(i.id + '-e');
        m.textContent = ok ? '' : i.dataset.err; m.hidden = ok;
        if (!ok && !first) first = i;
      });
      if (first) { e.preventDefault(); e.stopImmediatePropagation(); first.focus(); return; }
      if (!f.getAttribute('action')) { e.preventDefault(); f.querySelector('.co-msg').hidden = false; }
    }, true);
  });

  // Butonul fix se ascunde cand un formular e pe ecran.
  var st = document.querySelector('.co-stick'), seen = new Set();
  if (st && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { x.isIntersecting ? seen.add(x.target) : seen.delete(x.target); });
      st.classList.toggle('is-off', seen.size > 0);
    });
    document.querySelectorAll('.co-form').forEach(function (x) { io.observe(x); });
  }
  // Livrare (ora Italiei): zi lucratoare inainte de data-cutoff = azi, cel tarziu urmatoarea zi lucratoare; altfel = pana in urmatoarea zi lucratoare.
  var HOL = ['1-1', '1-6', '4-25', '5-1', '6-2', '8-15', '11-1', '12-8', '12-25', '12-26'], EASTER = ['2027-3-29', '2028-4-17', '2029-4-2'];
  function work(d) {
    var m = (d.getUTCMonth() + 1) + '-' + d.getUTCDate();
    return d.getUTCDay() % 6 && HOL.indexOf(m) < 0 && EASTER.indexOf(d.getUTCFullYear() + '-' + m) < 0;
  }
  try {
    var now = new Date(), tz = 'Europe/Rome';
    var p = new Intl.DateTimeFormat('en-CA', { timeZone: tz }).format(now).split('-');
    var h = +new Intl.DateTimeFormat('en-GB', { timeZone: tz, hour: '2-digit', hourCycle: 'h23' }).format(now);
    var d = new Date(Date.UTC(+p[0], p[1] - 1, +p[2])), today = work(d), n = 0;
    do { d.setUTCDate(d.getUTCDate() + 1); n++; } while (!work(d));
    var day = (n === 1 ? 'domani, ' : '') + new Intl.DateTimeFormat('it-IT', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(d);
    document.querySelectorAll('[data-eta]').forEach(function (x) {
      x.textContent = (today && h < +x.dataset.cutoff ? 'oggi o al massimo ' : 'entro ') + day;
    });
  } catch (e) {}

  // Stoc: apare doar cu un numar real in data-stock.
  document.querySelectorAll('[data-stock]').forEach(function (x) {
    var n = parseInt(x.dataset.stock, 10);
    if (n > 0) { x.querySelector('b').textContent = n + (n === 1 ? ' pezzo' : ' pezzi'); x.hidden = false; }
  });
  document.querySelectorAll('[data-year]').forEach(function (x) { x.textContent = new Date().getFullYear(); });
})();
