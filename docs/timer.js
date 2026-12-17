/* Kondiedző – pihenőidőzítő. Az oldaltól külön fut, hogy a visszaszámlálás ne rajzolja újra az egész felületet. */
(function () {
  var KEY = 'kondiedzo.hang', end = 0, total = 0, tick = null, hideT = null, ac = null, el = null;
  function soundOn() { try { return localStorage.getItem(KEY) !== '0'; } catch (e) { return true; } }
  function css() {
    var s = document.createElement('style');
    s.textContent = '#kd-rest{position:fixed;left:0;right:0;bottom:0;z-index:60;background:#151311;color:#ECE7DE;border-top:4px solid #C4532D;padding:14px 18px calc(14px + env(safe-area-inset-bottom));display:none;font-family:"Archivo",sans-serif}' +
      '#kd-rest.on{display:block}#kd-rest.kesz{background:#C4532D}' +
      '#kd-rest .w{max-width:1100px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px}' +
      '#kd-rest .t{flex:1 1 180px;min-width:0}' +
      '#kd-rest .l{margin:0;font-family:"Archivo Narrow",sans-serif;letter-spacing:0.04em;font-size:15px;line-height:1.35;color:#D8D2C8;overflow-wrap:anywhere}#kd-rest.kesz .l{color:#FFFFFF}' +
      '#kd-rest .n{margin:2px 0 0;font-family:"Archivo",sans-serif;font-stretch:78%;font-weight:800;font-size:44px;line-height:1;letter-spacing:0.01em;font-variant-numeric:tabular-nums}' +
      '#kd-rest .b{display:flex;flex-wrap:wrap;gap:10px}' +
      '#kd-rest button{min-height:56px;min-width:64px;padding:0 18px;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer;border:2px solid #ECE7DE;background:transparent;color:#ECE7DE}' +
      '#kd-rest button.p{background:#ECE7DE;color:#151311}' +
      '#kd-rest .bar{height:4px;background:#3B3530;margin-top:10px}#kd-rest .bar i{display:block;height:100%;background:#C4532D;width:0}#kd-rest.kesz .bar{display:none}' +
      '@media (max-width:560px){#kd-rest{padding:10px 12px calc(10px + env(safe-area-inset-bottom))}#kd-rest .w{gap:8px 10px}#kd-rest .t{flex:1 1 100%}#kd-rest .n{font-size:38px}#kd-rest .b{flex:1 1 100%;flex-wrap:nowrap}#kd-rest button{flex:1 1 0;padding:0 8px;min-width:0;font-size:13px}}' +
      '@media print{#kd-rest{display:none!important}}';
    document.head.appendChild(s);
  }
  function build() {
    css();
    el = document.createElement('div'); el.id = 'kd-rest'; el.setAttribute('role', 'timer'); el.setAttribute('aria-live', 'off');
    el.innerHTML = '<div class="w"><div class="t"><p class="l"></p><p class="n">0:00</p></div><div class="b">' +
      '<button type="button" data-a="plus">+15 mp</button><button type="button" data-a="hang"></button><button type="button" class="p" data-a="skip">Kihagyom</button></div></div><div class="bar"><i></i></div>';
    el.addEventListener('click', function (e) {
      var a = e.target.closest('button'); a = a && a.getAttribute('data-a');
      if (a === 'plus') { end += 15000; total += 15; draw(); }
      else if (a === 'skip') stop();
      else if (a === 'hang') { try { localStorage.setItem(KEY, soundOn() ? '0' : '1'); } catch (x) {} draw(); }
      else if (el.classList.contains('kesz')) stop();
    });
    document.body.appendChild(el);
    document.addEventListener('visibilitychange', function () { if (!document.hidden && end) draw(); });
  }
  function fmt(sec) { var m = Math.floor(sec / 60), s = sec % 60; return m + ':' + (s < 10 ? '0' : '') + s; }
  function draw() {
    var left = Math.max(0, Math.ceil((end - Date.now()) / 1000));
    el.querySelector('.n').textContent = fmt(left);
    el.querySelector('.bar i').style.width = (total ? (1 - left / total) * 100 : 0) + '%';
    el.querySelector('[data-a="hang"]').textContent = soundOn() ? 'Hang: be' : 'Hang: ki';
    if (left <= 0 && end) done();
  }
  function beep() {
    if (!soundOn() || !ac) return;
    try {
      if (ac.state === 'suspended') ac.resume();
      [0, 0.28, 0.56].forEach(function (t, i) {
        var o = ac.createOscillator(), g = ac.createGain(), at = ac.currentTime + t;
        o.frequency.value = i === 2 ? 1175 : 880; o.type = 'sine';
        g.gain.setValueAtTime(0.0001, at); g.gain.exponentialRampToValueAtTime(0.35, at + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, at + 0.22);
        o.connect(g); g.connect(ac.destination); o.start(at); o.stop(at + 0.25);
      });
    } catch (e) {}
  }
  function done() {
    clearInterval(tick); tick = null; end = 0;
    el.classList.add('kesz'); el.setAttribute('aria-live', 'assertive');
    el.querySelector('.n').textContent = 'Mehet!';
    el.querySelector('[data-a="plus"]').style.display = 'none';
    el.querySelector('[data-a="skip"]').textContent = 'Rendben';
    beep(); try { if (navigator.vibrate) navigator.vibrate([250, 120, 250, 120, 400]); } catch (e) {}
    clearTimeout(hideT); hideT = setTimeout(stop, 8000);
  }
  function stop() { clearInterval(tick); tick = null; clearTimeout(hideT); end = 0; if (el) { el.classList.remove('on', 'kesz'); el.setAttribute('aria-live', 'off'); document.body.style.paddingBottom = ''; } }
  window.KDTimer = {
    start: function (sec, label) {
      if (!el) build();
      try { if (!ac) { var A = window.AudioContext || window.webkitAudioContext; if (A) ac = new A(); } if (ac && ac.state === 'suspended') ac.resume(); } catch (e) {}
      clearInterval(tick); clearTimeout(hideT);
      total = sec; end = Date.now() + sec * 1000;
      el.classList.remove('kesz'); el.classList.add('on'); el.setAttribute('aria-live', 'off');
      el.querySelector('.l').textContent = 'Pihenő · ' + (label || '');
      el.querySelector('[data-a="plus"]').style.display = '';
      el.querySelector('[data-a="skip"]').textContent = 'Kihagyom';
      draw(); tick = setInterval(draw, 250); document.body.style.paddingBottom = el.offsetHeight + 'px';
    },
    stop: stop,
    running: function () { return !!end; }
  };
})();
