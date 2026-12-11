import { setupSearch } from './search.js';

setupSearch();

const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('#main-nav');
function setMenu(open) {
  nav.classList.toggle('open', open);
  toggle.setAttribute('aria-expanded', String(open));
}
toggle.addEventListener('click', () => setMenu(toggle.getAttribute('aria-expanded') === 'false'));
nav.addEventListener('click', (event) => {
  if (event.target.closest('a')) {
    if (toggle.getAttribute('aria-expanded') === 'true' && toggle.getClientRects().length) toggle.focus();
    setMenu(false);
  }
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    toggle.focus();
  }
});

const zoomLink = document.querySelector('[data-zoom]');
if (zoomLink && typeof HTMLDialogElement !== 'undefined' && 'showModal' in HTMLDialogElement.prototype) {
  const dialog = document.createElement('dialog');
  dialog.className = 'zoom-dialog';
  dialog.setAttribute('aria-label', '教材画面の拡大表示');
  const close = document.createElement('button');
  close.className = 'button secondary';
  close.textContent = '閉じる';
  close.addEventListener('click', () => dialog.close());
  const image = document.createElement('img');
  image.alt = zoomLink.querySelector('img').alt;
  dialog.append(close, image);
  document.body.append(dialog);
  zoomLink.addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    image.src = zoomLink.href;
    dialog.showModal();
  });
}
