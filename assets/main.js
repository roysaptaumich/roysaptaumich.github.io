'use strict';

// The complete publication list is readable even when JavaScript is disabled.
const tools = document.querySelector('[data-paper-tools]');
if (tools) {
  const search = document.querySelector('#paper-search');
  const filters = [...document.querySelectorAll('[data-filter]')];
  const papers = [...document.querySelectorAll('[data-paper]')];
  const groups = [...document.querySelectorAll('[data-paper-group]')];
  const count = document.querySelector('[data-result-count]');
  const empty = document.querySelector('[data-empty]');
  let topic = 'all';

  function updatePapers() {
    const words = search.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let visible = 0;
    for (const paper of papers) {
      const matchesTopic = topic === 'all' || paper.dataset.topics.split(' ').includes(topic);
      const matchesSearch = words.every(word => paper.textContent.toLocaleLowerCase().includes(word));
      paper.hidden = !(matchesTopic && matchesSearch);
      if (!paper.hidden) visible += 1;
    }
    for (const group of groups) {
      group.hidden = ![...group.querySelectorAll('[data-paper]')].some(paper => !paper.hidden);
    }
    count.textContent = `${visible} of ${papers.length} papers shown`;
    empty.hidden = visible !== 0;
  }

  for (const filter of filters) {
    filter.addEventListener('click', () => {
      topic = filter.dataset.filter;
      for (const item of filters) item.setAttribute('aria-pressed', String(item === filter));
      updatePapers();
    });
  }
  search.addEventListener('input', updatePapers);
  tools.hidden = false;
  const searchPanel = tools.closest('[data-paper-search]');
  if (searchPanel) searchPanel.hidden = false;
  updatePapers();
}
