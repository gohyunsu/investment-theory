'use strict';

const replay = document.querySelector('[data-replay]');
const guides = [...replay.querySelectorAll('[data-replay-guide]')];
const outlines = [...replay.querySelectorAll('[data-replay-outline]')];
const episodes = [...replay.querySelectorAll('.replay-episodes a')];
const sectionLinks = [...replay.querySelectorAll('.replay-outline a')];
let current = guides[0];

function showReplay() {
  const target = document.getElementById(location.hash.slice(1));
  current = location.hash ? target?.closest('[data-replay-guide]') || current : guides[0];
  guides.forEach(guide => { guide.hidden = guide !== current; });
  outlines.forEach(outline => { outline.hidden = outline.dataset.replayOutline !== current.id; });
  for (const link of episodes) {
    if (link.hash === '#' + current.id) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
  for (const link of sectionLinks) {
    if (link.hash === location.hash) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
  if (target?.closest('[data-replay-guide]')) target.scrollIntoView({ block: 'start' });
}

window.addEventListener('hashchange', showReplay);
showReplay();
