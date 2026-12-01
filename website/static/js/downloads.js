const filterButtons = document.querySelectorAll('[data-filter]');
const releaseCards = document.querySelectorAll('[data-release-type]');

filterButtons.forEach((button) => {
  button.addEventListener('click', () => {
    const filter = button.dataset.filter;

    filterButtons.forEach((item) => {
      const selected = item === button;
      item.classList.toggle('is-active', selected);
      item.setAttribute('aria-pressed', String(selected));
    });

    releaseCards.forEach((card) => {
      card.hidden = filter !== 'all' && card.dataset.releaseType !== filter;
    });
  });
});
