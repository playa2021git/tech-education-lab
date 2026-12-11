(() => {
  const root = document.documentElement;
  root.classList.add('js');

  const system = matchMedia('(prefers-color-scheme: dark)');
  let preference;
  try {
    preference = localStorage.getItem('tel-theme');
  } catch {
    // Continue with the system preference when storage is unavailable.
  }
  if (!['light', 'dark'].includes(preference)) preference = null;

  function apply() {
    const theme = preference ?? (system.matches ? 'dark' : 'light');
    root.dataset.theme = theme;
    const button = document.querySelector('#theme');
    if (button) {
      const label = theme === 'dark' ? 'ライトモードに切り替える' : 'ダークモードに切り替える';
      button.setAttribute('aria-label', label);
      button.title = label;
      button.textContent = theme === 'dark' ? '☀' : '☾';
    }
  }

  apply();
  system.addEventListener('change', apply);
  document.addEventListener('DOMContentLoaded', () => {
    apply();
    document.querySelector('#theme')?.addEventListener('click', () => {
      preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try {
        localStorage.setItem('tel-theme', preference);
      } catch {
        // An in-page theme change remains available.
      }
      apply();
    });
  });
})();
