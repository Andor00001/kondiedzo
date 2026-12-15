/* Kondiedző – kis sablon-futtató: a tervező vászon x-dc sablonját rajzolja ki böngészőben */
(function () {
  var root, tpl, comp, queued = false, lastScreen = null;
  var SAVE = ['gym', 'sel', 'goal', 'days', 'dur', 'flags', 'm', 'sex', 'age', 'body', 'profOpen', 'own', 'logged', 'email', 'log', 'done', 'finished', 'doneDate', 'anim', 'calView'];
  var KEY = 'kondiedzo.v1';
  function today() { var t = new Date(); return t.getFullYear() + '-' + (t.getMonth() + 1) + '-' + t.getDate(); }
  window.DCLogic = function (props) { this.props = props; };
  window.DCLogic.prototype.setState = function (o) {
    if (typeof o === 'function') o = o(this.state);
    Object.assign(this.state, o); schedule();
  };
  function schedule() { if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; render(); }); } }
  function get(path, scope) { var v = scope, ks = path.trim().split('.'); for (var i = 0; i < ks.length; i++) { if (v == null) return undefined; v = v[ks[i]]; } return v; }
  var RX = /\{\{([^}]+)\}\}/g, ONE = /^\{\{([^}]+)\}\}$/;
  function interp(str, scope) { var m = str.match(ONE); if (m) return get(m[1], scope); return str.replace(RX, function (_, p) { var v = get(p, scope); return v == null ? '' : String(v); }); }
  function build(node, scope, out) {
    if (node.nodeType === 3) { var d = node.data; out.appendChild(document.createTextNode(d.indexOf('{{') >= 0 ? String(interp(d, scope) == null ? '' : interp(d, scope)) : d)); return; }
    if (node.nodeType !== 1) return;
    var tag = node.localName, i;
    if (tag === 'sc-for') {
      var list = interp(node.getAttribute('list'), scope) || [], as = node.getAttribute('as');
      list.forEach(function (it) { var sc = Object.create(scope); sc[as] = it; for (var j = 0; j < node.childNodes.length; j++) build(node.childNodes[j], sc, out); });
      return;
    }
    if (tag === 'sc-if') { if (interp(node.getAttribute('value'), scope)) for (i = 0; i < node.childNodes.length; i++) build(node.childNodes[i], scope, out); return; }
    var el = node.cloneNode(false), attrs = Array.prototype.slice.call(el.attributes);
    attrs.forEach(function (a) {
      var n = a.name;
      if (n.indexOf('hint-') === 0) { el.removeAttribute(n); return; }
      if (n.indexOf('on') === 0) {
        el.removeAttribute(n); var fn = interp(a.value, scope);
        if (typeof fn === 'function') { var ev = n.slice(2); if (ev === 'change' && el.localName === 'input' && el.type !== 'file' && el.type !== 'checkbox') ev = 'input'; el.addEventListener(ev, fn); }
        return;
      }
      if (a.value.indexOf('{{') >= 0) { var v = interp(a.value, scope); if (v == null || v === false) el.removeAttribute(n); else el.setAttribute(n, String(v)); }
    });
    if (el.localName === 'input' && el.hasAttribute('value')) el.value = el.getAttribute('value');
    for (i = 0; i < node.childNodes.length; i++) build(node.childNodes[i], scope, el);
    out.appendChild(el);
  }
  function keyOf(el) { return el && (el.id || el.getAttribute('aria-label') || el.getAttribute('name')); }
  function render() {
    var s = comp.state;
    if (s.screen !== lastScreen) { if (lastScreen !== null) window.scrollTo(0, 0); lastScreen = s.screen; if (location.hash.slice(1) !== s.screen) history.replaceState(null, '', '#' + s.screen); }
    var act = document.activeElement, k = keyOf(act), sel = null;
    try { if (act && act.selectionStart != null) sel = [act.selectionStart, act.selectionEnd]; } catch (e) {}
    var frag = document.createDocumentFragment();
    var vals = comp.renderVals(); for (var c = 0; c < tpl.childNodes.length; c++) build(tpl.childNodes[c], vals, frag);
    root.replaceChildren(frag);
    if (k) { var all = root.querySelectorAll('input,button,select,textarea,a'); for (var i = 0; i < all.length; i++) if (keyOf(all[i]) === k) { all[i].focus({ preventScroll: true }); if (sel) try { all[i].setSelectionRange(sel[0], sel[1]); } catch (e) {} break; } }
    save();
  }
  function save() { try { var o = {}; SAVE.forEach(function (k) { o[k] = comp.state[k]; }); o.doneDate = today(); localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) {} }
  function load() { try { var o = JSON.parse(localStorage.getItem(KEY) || 'null'); if (!o) return; if (o.doneDate !== today()) { o.done = {}; o.finished = false; } delete o.doneDate; Object.assign(comp.state, o); } catch (e) {} }
  window.addEventListener('DOMContentLoaded', function () {
    root = document.getElementById('app');
    var t = document.getElementById('tpl'); tpl = t.content;
    comp = new window.Component({});
    load();
    var h = location.hash.slice(1); if (h) comp.state.screen = h;
    window.addEventListener('hashchange', function () { var h = location.hash.slice(1); if (h && h !== comp.state.screen) comp.setState({ screen: h, art: '' }); });
    render();
    if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () {});
  });
})();
