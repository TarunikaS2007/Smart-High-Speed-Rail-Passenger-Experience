document.addEventListener('DOMContentLoaded', () => {
  const button = document.querySelector('.filter-button');

  if (button) {
    button.addEventListener('click', () => {
      button.textContent = 'Updated';
      setTimeout(() => {
        button.textContent = 'Refresh view';
      }, 1200);
    });
  }
});
