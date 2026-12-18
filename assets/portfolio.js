/* All values and labels are server-rendered. Without JS every metric stays visible. */
(() => {
  'use strict';
  const plots = document.querySelectorAll('.result-plot');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const animate = panel => {
    panel.classList.remove('show-bars');
    if (reduced.matches) return;
    void panel.offsetWidth;
    panel.classList.add('show-bars');
  };
  const onView = 'IntersectionObserver' in window && new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      animate(entry.target.querySelector('.plot-panel:not([hidden])'));
      onView.unobserve(entry.target);
    }
  }, {threshold: 0.35});
  for (const plot of plots) {
    const controls = plot.querySelector('.plot-controls');
    const buttons = [...controls.querySelectorAll('[aria-controls]')];
    const panels = buttons.map(button => document.getElementById(button.getAttribute('aria-controls')));
    if (!panels.every(panel => panel && plot.contains(panel))) continue;
    const select = (index, play = true) => {
      for (const [i, button] of buttons.entries()) {
        button.setAttribute('aria-pressed', String(i === index));
        panels[i].hidden = i !== index;
      }
      if (play) animate(panels[index]);
    };
    for (const [i, button] of buttons.entries()) {
      button.addEventListener('click', () => select(i));
      button.addEventListener('keydown', event => {
        if (!['ArrowRight', 'ArrowLeft'].includes(event.key)) return;
        event.preventDefault();
        const next = (i + (event.key === 'ArrowRight' ? 1 : -1) + buttons.length) % buttons.length;
        buttons[next].focus();
        select(next);
      });
    }
    controls.querySelector('.plot-replay').addEventListener('click', () => animate(panels.find(panel => !panel.hidden)));
    select(0, false);
    controls.hidden = false;
    if (onView) onView.observe(plot);
  }
  const locale = document.querySelector('.study-lang');
  if (locale) {
    const href = locale.getAttribute('href');
    const retainSection = () => {
      const id = location.hash.slice(1);
      const target = document.getElementById(id);
      locale.setAttribute('href', href + (target?.closest('main') ? location.hash : ''));
    };
    window.addEventListener('hashchange', retainSection);
    locale.addEventListener('click', retainSection);
    retainSection();
  }
  let folded = [];
  window.addEventListener('beforeprint', () => {
    folded = [...document.querySelectorAll('.case-method:not([open])')];
    folded.forEach(item => { item.open = true; });
  });
  window.addEventListener('afterprint', () => {
    folded.forEach(item => { item.open = false; });
    folded = [];
  });
})();
