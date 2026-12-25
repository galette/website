/* Language list: closed by Escape or by a click elsewhere */
document.querySelectorAll('.pick details').forEach((list) => {
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && list.open) {
      list.open = false;
      list.querySelector('summary').focus();
    }
  });
  document.addEventListener('click', (event) => {
    if (!list.contains(event.target)) list.open = false;
  });
});

/* Light or dark: as the visitor's system, until they choose. The name of the button says what a click gives. */
const button = document.getElementById('theme');
if (button) {
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : system.matches);
  const name = () => {
    button.title = isDark() ? button.dataset.light : button.dataset.dark;
    button.setAttribute('aria-label', button.title);
  };
  button.addEventListener('click', () => {
    root.dataset.theme = isDark() ? 'light' : 'dark';
    try { localStorage.setItem('doc-theme', root.dataset.theme); } catch (e) { /* private browsing */ }
    name();
  });
  system.addEventListener('change', name);
  name();
  button.hidden = false;
}

/* Beside the text the lists stay open, above it they fold. Same widths as in the stylesheet. */
[['.menu', '(max-width: 820px)'], ['.toc', '(max-width: 1180px)']].forEach(([selector, query]) => {
  const details = document.querySelector(`.side${selector} > details`);
  if (!details) return;
  const summary = details.querySelector('summary');
  const narrow = matchMedia(query);
  const fit = () => {
    details.open = !narrow.matches;
    summary.tabIndex = narrow.matches ? 0 : -1;
  };
  summary.addEventListener('click', (event) => {
    if (!narrow.matches) event.preventDefault();
  });
  narrow.addEventListener('change', fit);
  fit();
});

/* What scrolls inside the page has to be reachable with a keyboard */
const reach = () => document.querySelectorAll('main pre').forEach((code) => {
  if (code.scrollWidth > code.clientWidth) code.tabIndex = 0;
  else code.removeAttribute('tabindex');
});
addEventListener('resize', reach);
reach();

/* Current section in the contents of the page */
const entries = [...document.querySelectorAll('.toc a')]
  .map((link) => ({ link, heading: document.getElementById(decodeURIComponent(link.hash.slice(1))) }))
  .filter((entry) => entry.heading);
if (entries.length) {
  let current;
  const spy = () => {
    const next = entries.filter((entry) => entry.heading.getBoundingClientRect().top < 140).pop() || entries[0];
    if (next === current) return;
    if (current) current.link.removeAttribute('aria-current');
    current = next;
    current.link.setAttribute('aria-current', 'true');
  };
  addEventListener('scroll', spy, { passive: true });
  spy();
}

/* Slider of a version page: the second screen is cut where the cursor is */
document.querySelectorAll('.cmp').forEach((cmp) => {
  const range = cmp.querySelector('input[type="range"]');
  const set = () => cmp.style.setProperty('--x', `${range.value}%`);
  range.addEventListener('input', set);
  set();
});

/* Sections of a version page: the bar comes once the cards are passed, and marks the section being read */
document.querySelectorAll('.sections').forEach((bar) => {
  const cards = document.querySelector(bar.querySelector('.up').hash);
  const row = bar.querySelector('.row');
  const sections = [...row.querySelectorAll('a')].map((link) => ({ link, section: document.querySelector(link.hash) }));
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let current;
  const follow = () => {
    bar.classList.toggle('shown', cards.getBoundingClientRect().bottom <= bar.offsetHeight + 4);
    const next = sections.filter((entry) => entry.section.getBoundingClientRect().top < innerHeight * 0.35).pop();
    if (next === current) return;
    if (current) current.link.removeAttribute('aria-current');
    current = next;
    if (!current) return;
    current.link.setAttribute('aria-current', 'true');
    row.scrollTo({
      left: current.link.offsetLeft - row.offsetLeft - (row.clientWidth - current.link.offsetWidth) / 2,
      behavior: still.matches ? 'auto' : 'smooth',
    });
  };
  bar.classList.add('float');
  addEventListener('scroll', follow, { passive: true });
  addEventListener('resize', follow);
  follow();
  // Only once in place, so that nothing moves while the page loads
  requestAnimationFrame(() => requestAnimationFrame(() => bar.classList.add('slide')));
});

/* Home page: the screen moves on to Galette 2.0 once it is visible */
document.querySelectorAll('.laptop').forEach(laptop => {
  laptop.classList.add('wait');
  new IntersectionObserver((entries, observer) => {
    if (entries.some(entry => entry.isIntersecting)) {
      laptop.classList.remove('wait');
      observer.disconnect();
    }
  }, { threshold: 0.6 }).observe(laptop);
});

/* Plugin releases: only those of the chosen version of Galette, the latest one at first */
const series = [...document.querySelectorAll('.plugin-series')];
if (series.length) {
  const links = [...document.querySelectorAll('.pick-version a')];
  const show = (id) => {
    series.forEach((section) => { section.hidden = section.id !== id; });
    links.forEach((link) => {
      if (link.hash === `#${id}`) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  };
  const fromUrl = () => {
    const id = location.hash.slice(1);
    if (series.some((section) => section.id === id)) show(id);
  };
  links.forEach((link) => link.addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    // The address can be shared, but the page does not scroll away from the choice
    event.preventDefault();
    history.replaceState(null, '', link.hash);
    show(link.hash.slice(1));
  }));
  addEventListener('hashchange', fromUrl);
  show(series[0].id);
  fromUrl();
}
