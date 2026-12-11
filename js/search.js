const normalize = (value) => value.normalize('NFKC').toLocaleLowerCase('ja').trim();

export function setupSearch() {
  const filters = document.querySelector('.filters');
  if (!filters) return;
  const input = document.querySelector('#query');
  const tag = document.querySelector('#tag');
  const reset = document.querySelector('#reset');
  const count = document.querySelector('#result-count');
  const empty = document.querySelector('#empty-results');
  const buttons = [...filters.querySelectorAll('[data-category-filter]')];
  const cards = [...document.querySelectorAll('.library-card')].map((element) => ({
    element,
    text: normalize(element.dataset.search),
    category: element.dataset.category,
    tags: JSON.parse(element.dataset.tags),
  }));
  let category = '';

  function update() {
    const terms = normalize(input.value).split(/\s+/).filter(Boolean);
    let matched = 0;
    for (const card of cards) {
      const visible = (!category || category === card.category)
        && (!tag.value || card.tags.includes(tag.value))
        && terms.every((term) => card.text.includes(term));
      card.element.hidden = !visible;
      if (visible) matched += 1;
    }
    count.textContent = `${matched}件の教材`;
    empty.hidden = matched !== 0;
    reset.hidden = !category && !tag.value && terms.length === 0;
  }

  function selectCategory(value) {
    category = value;
    for (const button of buttons) {
      button.setAttribute('aria-pressed', String(button.dataset.categoryFilter === category));
    }
    update();
  }

  input.addEventListener('input', update);
  tag.addEventListener('change', update);
  for (const button of buttons) {
    button.addEventListener('click', () => selectCategory(button.dataset.categoryFilter));
  }
  for (const link of document.querySelectorAll('[data-quick-filter]')) {
    link.addEventListener('click', () => {
      input.value = '';
      tag.value = '';
      selectCategory(link.dataset.quickFilter);
    });
  }
  reset.addEventListener('click', () => {
    input.value = '';
    tag.value = '';
    input.focus();
    selectCategory('');
  });
  filters.hidden = false;
  update();
}
