(function () {
  'use strict';

  const toolbar = document.getElementById('event-browser-toolbar');
  if (!toolbar) return;

  const filters = Array.from(toolbar.querySelectorAll('[data-topic]'));
  const entries = Array.from(document.querySelectorAll('.event-entry'));
  const count = toolbar.querySelector('.event-result-count');

  filters.forEach(button => {
    button.addEventListener('click', () => {
      const topic = button.dataset.topic;
      let visibleCount = 0;

      filters.forEach(filter => {
        filter.setAttribute('aria-pressed', String(filter === button));
      });

      entries.forEach(entry => {
        const matches = topic === 'all' || entry.dataset.topics.split(' ').includes(topic);
        entry.hidden = !matches;
        if (matches) visibleCount++;
      });

      count.textContent = `${visibleCount} ${visibleCount === 1 ? 'event' : 'events'}`;
    });
  });

  toolbar.hidden = false;
})();
