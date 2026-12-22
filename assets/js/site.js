/* Lidera Esquadrias — comportamento do site (menu, revelações, galeria ampliável, eventos) */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;

  /* ---------- Cabeçalho: fundo ao rolar ---------- */
  var topo = doc.querySelector('[data-topo]');
  function aoRolar() { if (topo) topo.classList.toggle('topo--solido', window.scrollY > 40); }
  aoRolar();
  window.addEventListener('scroll', aoRolar, { passive: true });

  /* ---------- Menu mobile ---------- */
  var botao = doc.querySelector('[data-menu]'), nav = doc.getElementById('nav');
  function menu(abrir) {
    root.classList.toggle('menu-aberto', abrir);
    botao.setAttribute('aria-expanded', abrir ? 'true' : 'false');
    botao.setAttribute('aria-label', abrir ? 'Fechar menu' : 'Abrir menu');
  }
  if (botao && nav) {
    botao.addEventListener('click', function () { menu(!root.classList.contains('menu-aberto')); });
    nav.addEventListener('click', function (ev) { if (ev.target.closest('a')) menu(false); });
    doc.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && root.classList.contains('menu-aberto')) { menu(false); botao.focus(); }
    });
    window.matchMedia('(min-width: 961px)').addEventListener('change', function () { menu(false); });
  }

  /* ---------- Revelação suave ao entrar na tela ---------- */
  var alvos = doc.querySelectorAll('[data-reveal]');
  var reduz = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduz || !('IntersectionObserver' in window)) {
    alvos.forEach(function (el) { el.classList.add('visivel'); });
  } else {
    var obs = new IntersectionObserver(function (itens) {
      itens.forEach(function (it) {
        if (it.isIntersecting) { it.target.classList.add('visivel'); obs.unobserve(it.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    alvos.forEach(function (el) { obs.observe(el); });
    /* garantia: nada fica invisível se o observador falhar */
    setTimeout(function () {
      alvos.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight && r.bottom > 0) el.classList.add('visivel');
      });
    }, 1200);
  }

  /* ---------- Galeria ampliável (lightbox) ---------- */
  var fotos = Array.prototype.slice.call(doc.querySelectorAll('[data-lightbox]'));
  if (fotos.length) {
    var caixa = doc.createElement('div');
    caixa.className = 'lb';
    caixa.setAttribute('role', 'dialog');
    caixa.setAttribute('aria-modal', 'true');
    caixa.setAttribute('aria-label', 'Fotografia ampliada');
    caixa.hidden = true;
    caixa.innerHTML =
      '<button class="lb__fechar" type="button" aria-label="Fechar">&times;</button>' +
      '<button class="lb__nav lb__ant" type="button" aria-label="Fotografia anterior">&#8249;</button>' +
      '<figure><img alt=""><figcaption></figcaption></figure>' +
      '<button class="lb__nav lb__prox" type="button" aria-label="Próxima fotografia">&#8250;</button>' +
      '<p class="lb__conta" aria-live="polite"></p>';
    doc.body.appendChild(caixa);
    var imagem = caixa.querySelector('img'), legenda = caixa.querySelector('figcaption'),
        conta = caixa.querySelector('.lb__conta'), atual = 0, origem = null, toqueX = null;

    function mostrar(i) {
      atual = (i + fotos.length) % fotos.length;
      var a = fotos[atual], mini = a.querySelector('img');
      imagem.src = a.getAttribute('href');
      imagem.alt = mini ? mini.alt : '';
      legenda.textContent = mini ? mini.alt : '';
      conta.textContent = (atual + 1) + ' / ' + fotos.length;
    }
    function abrir(i, el) {
      origem = el; caixa.hidden = false; root.classList.add('lb-aberto'); mostrar(i);
      caixa.querySelector('.lb__fechar').focus();
    }
    function fechar() {
      caixa.hidden = true; root.classList.remove('lb-aberto'); imagem.removeAttribute('src');
      if (origem) origem.focus();
    }
    fotos.forEach(function (a, i) {
      a.addEventListener('click', function (ev) { ev.preventDefault(); abrir(i, a); });
    });
    caixa.querySelector('.lb__fechar').addEventListener('click', fechar);
    caixa.querySelector('.lb__ant').addEventListener('click', function () { mostrar(atual - 1); });
    caixa.querySelector('.lb__prox').addEventListener('click', function () { mostrar(atual + 1); });
    caixa.addEventListener('click', function (ev) { if (ev.target === caixa || ev.target.tagName === 'FIGURE') fechar(); });
    doc.addEventListener('keydown', function (ev) {
      if (caixa.hidden) return;
      if (ev.key === 'Escape') fechar();
      else if (ev.key === 'ArrowLeft') mostrar(atual - 1);
      else if (ev.key === 'ArrowRight') mostrar(atual + 1);
      else if (ev.key === 'Tab') {            /* mantém o foco dentro do diálogo */
        var bs = caixa.querySelectorAll('button'), p = bs[0], u = bs[bs.length - 1];
        if (ev.shiftKey && doc.activeElement === p) { ev.preventDefault(); u.focus(); }
        else if (!ev.shiftKey && doc.activeElement === u) { ev.preventDefault(); p.focus(); }
      }
    });
    caixa.addEventListener('touchstart', function (ev) { toqueX = ev.touches[0].clientX; }, { passive: true });
    caixa.addEventListener('touchend', function (ev) {
      if (toqueX === null) return;
      var d = ev.changedTouches[0].clientX - toqueX; toqueX = null;
      if (Math.abs(d) > 50) mostrar(atual + (d < 0 ? 1 : -1));
    }, { passive: true });
  }

  /* ---------- Eventos de conversão ----------
     Só enviam dados se GTM / Google Analytics / Meta Pixel estiverem configurados
     em fonte/conteudo.json. Sem IDs, nada é carregado nem enviado. */
  doc.addEventListener('click', function (ev) {
    var a = ev.target.closest('[data-evento]');
    if (!a) return;
    var nome = 'clique_' + a.getAttribute('data-evento'), local = a.getAttribute('data-local') || '';
    if (window.dataLayer) window.dataLayer.push({ event: nome, local: local, pagina: location.pathname });
    if (typeof window.gtag === 'function') window.gtag('event', nome, { local: local });
    if (typeof window.fbq === 'function' && a.getAttribute('data-evento') === 'whatsapp') window.fbq('track', 'Contact', { local: local });
  });
})();
