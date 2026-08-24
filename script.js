document.addEventListener('DOMContentLoaded', () => {
  const menuBtn = document.querySelector('.mobile-menu');
  const mobileNav = document.querySelector('#mobile-nav');

  if (menuBtn && mobileNav) {
    const toggleMenu = (show) => {
      const isExpanded = show !== undefined ? show : menuBtn.getAttribute('aria-expanded') !== 'true';
      menuBtn.setAttribute('aria-expanded', String(isExpanded));
      mobileNav.classList.toggle('show', isExpanded);
      mobileNav.hidden = !isExpanded;
    };

    menuBtn.addEventListener('click', () => toggleMenu());

    mobileNav.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => toggleMenu(false));
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') {
        toggleMenu(false);
      }
    });
  }
});
