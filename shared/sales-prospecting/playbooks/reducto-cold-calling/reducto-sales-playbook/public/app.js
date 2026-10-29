const input = document.querySelector('#q');
const group = document.querySelector('#group');
const cards = [...document.querySelectorAll('.objection')];
const toast = document.querySelector('#toast');
let toastTimer;

function announce(message) {
  toast.textContent = message;
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.hidden = true; }, 3500);
}

function filter() {
  const terms = input.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
  let visible = 0;
  for (const card of cards) {
    const category = card.querySelector('.tag').textContent.toLowerCase();
    const haystack = `${card.textContent} ${card.dataset.search}`.toLocaleLowerCase();
    const matches = terms.every(term => haystack.includes(term));
    card.hidden = !(matches && (group.value === 'all' || category.startsWith(group.value)));
    if (!card.hidden) visible++;
  }
  document.querySelector('#count').textContent = `${visible} of ${cards.length} responses`;
  document.querySelector('#empty').hidden = visible !== 0;
}

input.addEventListener('input', filter);
group.addEventListener('change', filter);
document.querySelector('#clear').addEventListener('click', () => {
  input.value = '';
  group.value = 'all';
  filter();
  input.focus();
});
document.querySelector('#find-objection').addEventListener('click', () => {
  requestAnimationFrame(() => input.focus({ preventScroll: true }));
});
document.addEventListener('keydown', event => {
  const editing = event.target.closest('input, textarea, select, [contenteditable="true"]');
  if (event.key === '/' && !editing && !event.metaKey && !event.ctrlKey && !event.altKey) {
    event.preventDefault();
    location.hash = 'objections';
    input.focus({ preventScroll: true });
  }
  if (event.key === 'Escape' && event.target === input) {
    input.value = '';
    filter();
  }
});

async function copyText(text, fallbackElement) {
  try {
    if (!navigator.clipboard || !window.isSecureContext) throw new Error('Clipboard unavailable');
    await navigator.clipboard.writeText(text);
    announce('Copied to clipboard');
  } catch {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(fallbackElement);
    selection.removeAllRanges();
    selection.addRange(range);
    announce('Text selected. Press Ctrl+C or Command+C to copy.');
  }
}

// Copy controls sit outside the text, so only the spoken words go to the clipboard.
for (const quote of document.querySelectorAll('blockquote')) {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'copy-button';
  button.textContent = 'Copy script';
  button.setAttribute('aria-label', `Copy script: ${quote.textContent.trim().slice(0, 65)}`);
  button.addEventListener('click', () => copyText(quote.innerText.trim(), quote));
  quote.insertAdjacentElement('afterend', button);
}

function revealDeepLink() {
  const id = location.hash.slice(1);
  const card = cards.find(item => item.id === id);
  if (!card) return;
  input.value = '';
  group.value = 'all';
  filter();
  card.scrollIntoView({ block: 'start' });
}
window.addEventListener('hashchange', revealDeepLink);
revealDeepLink();

document.querySelector('#print').addEventListener('click', () => window.print());
let savedFilter;
window.addEventListener('beforeprint', () => {
  if (!savedFilter) savedFilter = { query: input.value, group: group.value };
  input.value = '';
  group.value = 'all';
  filter();
});
window.addEventListener('afterprint', () => {
  if (!savedFilter) return;
  input.value = savedFilter.query;
  group.value = savedFilter.group;
  savedFilter = undefined;
  filter();
});
filter();
