(() => {
  const sidebar = document.querySelector('.sidebar');
  const main = document.querySelector('.main-content');
  if (!sidebar || !main) return;

  const backdrop = document.createElement('div');
  backdrop.className = 'sidebar-backdrop';
  document.body.appendChild(backdrop);

  const topbar = main.querySelector('.topbar');
  if (topbar) {
    const button = document.createElement('button');
    button.className = 'mobile-menu-button';
    button.type = 'button';
    button.setAttribute('aria-label', 'Toggle navigation');
    button.setAttribute('aria-expanded', 'false');
    button.innerHTML = '&#9776;';
    topbar.insertBefore(button, topbar.firstChild);
    const close = () => {
      document.body.classList.remove('sidebar-open');
      button.setAttribute('aria-expanded', 'false');
    };
    button.addEventListener('click', () => {
      const opened = document.body.classList.toggle('sidebar-open');
      button.setAttribute('aria-expanded', String(opened));
    });
    backdrop.addEventListener('click', close);
    sidebar.querySelectorAll('a').forEach(link => link.addEventListener('click', close));
    document.addEventListener('keydown', event => { if (event.key === 'Escape') close(); });
  }

  // Mark the current workspace destination, including pages with query strings.
  const currentPath = window.location.pathname.replace(/\/$/, '') || '/';
  sidebar.querySelectorAll('a[href]').forEach(link => {
    const linkPath = new URL(link.href, window.location.origin).pathname.replace(/\/$/, '') || '/';
    if (linkPath === currentPath) link.classList.add('active');
  });
})();
