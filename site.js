(function(){
  // Formulaire d'inscription : identifiant Formspree à renseigner (https://formspree.io/f/...).
  var ENDPOINT = 'https://formspree.io/f/VOTRE_ID';
  // Prise de rendez-vous : lien Calendly, Cal.com ou Google Agenda à renseigner. Vide : les boutons mènent à #demo.
  var DEMO_URL = '';
  // Prix par recrue accueillie, en euros HT. null tant qu'il n'est pas fixé : l'estimation affiche alors la formule.
  var PRICE_PER_ARRIVAL = null;
  var FREE_ARRIVALS = 2;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Mesure : points d'intégration, aucun prestataire chargé ici ----------
  // Chaque événement est poussé dans window.dataLayer s'il existe déjà (outil installé ailleurs),
  // et diffusé en CustomEvent 'landing:track' sur document. Aucune donnée saisie n'est transmise.
  // Ajouter ?debug-track à l'URL pour voir les événements dans la console.
  var PAGE = document.body.getAttribute('data-page') || 'accueil';
  var host = location.hostname;
  var isDev = location.protocol === 'file:' || host === 'localhost' || host === '127.0.0.1' || host === '[::1]' || /\.(localhost|test)$/.test(host);
  var debug = /[?&]debug-track\b/.test(location.search);
  window.__landingEvents = [];
  function track(name, params){
    var payload = { event: name, site: 'trame', page: PAGE, is_dev: isDev };
    for (var k in params) if (Object.prototype.hasOwnProperty.call(params, k)) payload[k] = params[k];
    window.__landingEvents.push(payload);
    if (Array.isArray(window.dataLayer)) window.dataLayer.push(payload);
    try { document.dispatchEvent(new CustomEvent('landing:track', { detail: payload })); } catch (e) {}
    if (debug && window.console) console.info('[landing:track]', name, payload);
  }
  track('page_view', {});

  // arrivée depuis une autre page avec une ancre vers les mentions (#mentions…) : ouvrir le panneau
  if (location.hash) {
    var landing = document.getElementById(location.hash.slice(1));
    if (landing && landing.tagName === 'DETAILS') { landing.open = true; landing.scrollIntoView(); }
  }

  // menu des petits écrans
  var menuBtn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (menuBtn && nav) {
    document.documentElement.classList.add('has-menu');
    var setMenu = function(open){ menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); nav.classList.toggle('is-open', open); };
    menuBtn.addEventListener('click', function(){ setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'); });
    nav.addEventListener('click', function(ev){ if (ev.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', function(ev){ if (ev.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menuBtn.focus(); } });
  }

  // clics sur les appels à l'action, y compris vers une autre page
  document.addEventListener('click', function(ev){
    var a = ev.target.closest('[data-cta],[data-plan]'); if (!a) return;
    if (a.hasAttribute('data-cta')) track('signup_cta_click', { placement: a.getAttribute('data-cta') });
    if (a.hasAttribute('data-plan')) track('plan_cta_click', { plan: a.getAttribute('data-plan') });
  });

  // liens internes : défiler sans ajouter l'ancre à l'URL, puis placer le focus sur la cible
  document.querySelectorAll('a[href^="#"]:not([href="#demo-msg"])').forEach(function(a){ a.addEventListener('click', function(ev){
    var t = document.querySelector(a.getAttribute('href')); if (!t) return;
    ev.preventDefault();
    if (t.tagName === 'DETAILS') t.open = true;
    t.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    var focusTarget = t.tagName === 'DETAILS' ? t.querySelector('summary') : t;
    if (focusTarget && focusTarget !== document.body && typeof focusTarget.focus === 'function') {
      try { focusTarget.focus({ preventScroll: true }); } catch (e) { focusTarget.focus(); }
    }
  }); });

  // navigation : signale la section en cours de lecture (aria-current)
  var navLinks = document.querySelectorAll('.nav__link');
  if ('IntersectionObserver' in window && navLinks.length) {
    var byId = {};
    navLinks.forEach(function(l){ byId[l.getAttribute('href').slice(1)] = l; });
    var spy = new IntersectionObserver(function(entries){
      entries.forEach(function(e){
        var l = byId[e.target.id]; if (!l) return;
        if (e.isIntersecting) { navLinks.forEach(function(o){ o.removeAttribute('aria-current'); }); l.setAttribute('aria-current', 'location'); }
        else if (l.hasAttribute('aria-current')) l.removeAttribute('aria-current');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(byId).forEach(function(id){ var s = document.getElementById(id); if (s) spy.observe(s); });
  }

  // la réponse du renard s'écrit lettre à lettre, une seule fois, quand la bulle est à l'écran.
  // Le texte complet reste dans le HTML : sa place est réservée, rien ne bouge pendant la frappe.
  var typing = document.querySelector('[data-typing]');
  if (typing && !reduce && 'IntersectionObserver' in window) {
    var full = typing.textContent, shown = document.createElement('span'), rest = document.createElement('span');
    rest.className = 'typing__rest'; rest.textContent = full;
    typing.textContent = ''; typing.appendChild(shown); typing.appendChild(rest);
    var type = function(){
      var n = 0;
      var tick = function(){
        n++; shown.textContent = full.slice(0, n); rest.textContent = full.slice(n);
        if (n < full.length) setTimeout(tick, full.charAt(n - 1) === ',' ? 220 : 34);
      };
      setTimeout(tick, 700);
    };
    var seen = new IntersectionObserver(function(entries){
      if (entries.some(function(e){ return e.isIntersecting; })) { seen.disconnect(); type(); }
    }, { threshold: 0.6 });
    seen.observe(typing);
  }

  // formulaire : mêmes champs, validations et messages que la V1
  var f = document.getElementById('beta-form');
  if (f) setupForm();
  function setupForm(){
  var msg = document.getElementById('form-msg'), btn = document.getElementById('submit-btn');
  var started = false;
  function markStart(){ if (started) return; started = true; track('signup_form_start', {}); }
  f.addEventListener('input', markStart);
  f.addEventListener('change', markStart);
  function say(text, isError){ msg.textContent = text; msg.classList.toggle('is-error', !!isError); }
  // erreurs de saisie affichées sous le champ concerné (reliées par aria-describedby)
  var emailErr = document.getElementById('email-err'), consentErr = document.getElementById('consent-err');

  f.addEventListener('submit', function(ev){
    ev.preventDefault();
    var email = f.email, consent = f.consent;
    email.setAttribute('aria-invalid', 'false');
    consent.removeAttribute('aria-invalid');
    emailErr.textContent = ''; consentErr.textContent = ''; say('', false);
    if (!email.value || !email.checkValidity()) { email.setAttribute('aria-invalid', 'true'); emailErr.textContent = 'Indiquez une adresse e-mail valide, par exemple prenom@entreprise.fr.'; email.focus(); track('signup_form_error', { error_type: 'invalid_email' }); return; }
    if (!consent.checked) { consent.setAttribute('aria-invalid', 'true'); consentErr.textContent = 'Cochez la case d\'accord pour que nous puissions vous recontacter.'; consent.focus(); track('signup_form_error', { error_type: 'missing_consent' }); return; }
    if (f._gotcha.value) return;
    var done = function(){ document.getElementById('ok-mail').textContent = email.value; f.hidden = true; var ok = document.getElementById('form-ok'); ok.hidden = false; var sheet = f.closest('.sheet'); if (sheet) sheet.classList.add('is-ok'); ok.focus(); };
    if (ENDPOINT.indexOf('VOTRE_ID') !== -1) { say('Aperçu : le formulaire sera relié à votre boîte mail une fois l\'identifiant Formspree renseigné.', false); track('signup_form_error', { error_type: 'endpoint_not_configured' }); return; }
    btn.disabled = true; btn.textContent = 'Envoi…'; say('', false);
    fetch(ENDPOINT, { method: 'POST', body: new FormData(f), headers: { 'Accept': 'application/json' } })
      .then(function(r){
        if (r.ok) { done(); track('signup_form_success', {}); }
        else { var err = new Error('http'); err.status = r.status; throw err; }
      })
      .catch(function(err){
        say('L\'envoi n\'a pas abouti. Réessayez dans un instant, ou écrivez-nous à contact@votre-domaine.fr.', true);
        track('signup_form_error', err && err.status ? { error_type: 'server', http_status: err.status } : { error_type: 'network' });
      })
      .then(function(){ btn.disabled = false; btn.textContent = 'Commencer gratuitement'; });
  });
  }

  // ---------- Tarifs : démo et estimation ----------
  // Démo : sans lien, les boutons mènent au bandeau #demo, qui dit où en est la prise de rendez-vous.
  document.querySelectorAll('[data-demo]').forEach(function(a){
    if (DEMO_URL) { a.href = DEMO_URL; a.target = '_blank'; a.rel = 'noopener'; }
    a.addEventListener('click', function(ev){
      track('demo_click', { placement: a.getAttribute('data-demo'), configured: !!DEMO_URL });
      if (DEMO_URL || a.getAttribute('href') !== '#demo-msg') return;
      ev.preventDefault();
      var m = document.getElementById('demo-msg');
      m.textContent = 'La prise de rendez-vous arrive très vite. En attendant, écrivez-nous à contact@votre-domaine.fr : on vous propose un créneau.';
    });
  });

  var range = document.getElementById('arrivees');
  if (range) {
    var out = document.getElementById('arrivees-out'), freeEl = document.getElementById('est-free'), paidEl = document.getElementById('est-paid'),
        totalEl = document.getElementById('est-total'), noteEl = document.getElementById('est-note'), bigEl = document.getElementById('est-big');
    var euros = function(n){ return n.toLocaleString('fr-FR', { maximumFractionDigits: 0 }) + ' €'; };
    var used = false;
    var update = function(){
      var n = parseInt(range.value, 10), max = parseInt(range.max, 10);
      var free = Math.min(n, FREE_ARRIVALS), paid = Math.max(0, n - FREE_ARRIVALS);
      out.textContent = n >= max ? max + ' et plus' : n;
      range.setAttribute('aria-valuetext', (n >= max ? 'Au moins ' + max : n) + ' arrivées sur 12 mois');
      freeEl.textContent = free; paidEl.textContent = paid;
      if (PRICE_PER_ARRIVAL === null) {
        totalEl.textContent = paid ? paid + ' × prix par recrue' : '0 €';
        noteEl.textContent = 'Le prix par recrue est en cours de définition : le montant s\'affichera ici dès qu\'il sera fixé.';
      } else {
        totalEl.textContent = euros(paid * PRICE_PER_ARRIVAL) + ' HT';
        noteEl.textContent = paid + ' × ' + euros(PRICE_PER_ARRIVAL) + ' HT, facturés au fil des arrivées.';
      }
      bigEl.hidden = n < max;
    };
    range.addEventListener('input', function(){ update(); if (!used) { used = true; track('estimator_use', {}); } });
    range.addEventListener('change', function(){ track('estimator_value', { arrivals: parseInt(range.value, 10) }); });
    update();
  }

  // chiffres du problème : ils montent de 0 à leur valeur quand la section entre à l'écran.
  // Le HTML garde la valeur finale (sans script, ou si l'utilisateur limite les animations).
  var figures = Array.prototype.slice.call(document.querySelectorAll('.ledger dt'));
  if (figures.length && !reduce && 'IntersectionObserver' in window && window.requestAnimationFrame) {
    var NUM = /\d+(?:,\d+)?/g, DURATION = 1400;
    var parts = figures.map(function(el){
      var text = el.textContent;
      el.setAttribute('aria-label', text);
      return { el: el, text: text, nums: (text.match(NUM) || []).map(function(s){
        var dec = s.indexOf(',') === -1 ? 0 : s.split(',')[1].length;
        return { value: parseFloat(s.replace(',', '.')), dec: dec };
      }) };
    });
    var render = function(f, k){
      var i = 0;
      f.el.textContent = f.text.replace(NUM, function(){
        var n = f.nums[i++], v = n.value * k;
        return (n.dec ? v.toFixed(n.dec) : String(Math.round(v))).replace('.', ',');
      });
    };
    parts.forEach(function(f){ render(f, 0); });
    var run = function(){
      var start = null;
      var step = function(now){
        if (start === null) start = now;
        var x = Math.min(1, (now - start) / DURATION), k = 1 - Math.pow(1 - x, 3);
        parts.forEach(function(f){ render(f, k); });
        if (x < 1) requestAnimationFrame(step);
        else parts.forEach(function(f){ f.el.textContent = f.text; });
      };
      requestAnimationFrame(step);
    };
    var io = new IntersectionObserver(function(entries){
      if (entries.some(function(e){ return e.isIntersecting; })) { io.disconnect(); run(); }
    }, { threshold: 0.35 });
    io.observe(document.querySelector('.ledger'));
  }
})();
