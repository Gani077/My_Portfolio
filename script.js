const root = document.documentElement;
root.classList.add('js');
const nav = document.querySelector('nav');
const menu = document.querySelector('#menu');
const theme = document.querySelector('#theme');
function setTheme(light) {
  root.classList.toggle('light', light);
  theme.setAttribute('aria-pressed', String(light));
}
try { setTheme(localStorage.getItem('theme') === 'light'); } catch {}
theme.onclick = () => {
  setTheme(!root.classList.contains('light'));
  try { localStorage.setItem('theme', root.classList.contains('light') ? 'light' : 'dark'); } catch {}
};

function toggleMenu(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.onclick = () => {
  const open = !nav.classList.contains('open');
  toggleMenu(open);
  if (open) requestAnimationFrame(() => nav.querySelector('a').focus({preventScroll:true}));
};
document.addEventListener('click', e => {
  if (!menu.contains(e.target)) toggleMenu(false);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && nav.classList.contains('open')) {
    toggleMenu(false);
    menu.focus();
  }
});
document.addEventListener('focusin', e => {
  if (!nav.contains(e.target) && e.target !== menu) toggleMenu(false);
});
const sections = [...document.querySelectorAll('section')];
let queued = false;
function highlight() {
  queued = false;
  const atBottom = scrollY + innerHeight >= root.scrollHeight - 2;
  const current = atBottom ? sections[sections.length-1] :
    sections.filter(s => s.getBoundingClientRect().top <= innerHeight * .32 + 65).pop() || sections[0];
  for (const a of nav.querySelectorAll('a')) {
    if (a.hash === '#' + current.id) a.setAttribute('aria-current','location');
    else a.removeAttribute('aria-current');
  }
}
function schedule() {
  if (!queued) requestAnimationFrame(highlight);
  queued = true;
}
addEventListener('scroll',schedule,{passive:true});
addEventListener('resize',schedule);
highlight();
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) if (entry.isIntersecting) {
      entry.target.classList.add('reveal');
      observer.unobserve(entry.target);
    }
  });
  document.querySelectorAll('article,.skills div,.timeline>div').forEach(el=>observer.observe(el));
}

const dialog = document.querySelector('dialog');
if (dialog.showModal) {
  document.querySelectorAll('.shot').forEach(a => a.onclick = event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const img = dialog.querySelector('img');
    img.src = a.href;
    img.alt = a.firstElementChild.alt;
    dialog.showModal();
  });
  dialog.onclick = e => { if (e.target.tagName !== 'IMG') dialog.close(); };
}
const copy = document.querySelector('#copy');
copy.setAttribute('aria-live','polite');
copy.onclick = async () => {
  const address = copy.previousElementSibling;
  try {
    await navigator.clipboard.writeText(address.textContent);
    copy.textContent = 'Copied!';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(address);
    getSelection().removeAllRanges();
    getSelection().addRange(range);
    copy.textContent = 'Email selected';
  }
  setTimeout(()=>copy.textContent='Copy email',2200);
};

// Use the original Apps Script field names. Only acknowledge confirmed writes.
(() => {
  const form = document.querySelector('#message-form');
  const feedback = form.querySelector('#feedback');
  const draft = form.querySelector('#draft');
  const send = form.querySelector('[type=submit]');
  const fields = [...form.querySelectorAll('input,textarea')];
  const report = (text, ok=false) => {
    feedback.dataset.ok = String(ok);
    feedback.textContent = text;
  };
  function validate() {
    for (const field of fields) {
      field.setCustomValidity(field.value.trim() ? '' : 'Please fill in this field.');
    }
    return form.reportValidity();
  }
  form.oninput = event => {
    event.target.setCustomValidity('');
    report('');
  };
  draft.onclick = () => {
    if (send.disabled || !validate()) return;
    const [name,email,message] = fields.map(f => f.value.trim());
    const text = "Hi Ganesh, I'm " + name + ".\n\n" + message + "\n\nReply to: " + email;
    window.open('https://wa.me/' + draft.dataset.number + '?text=' + encodeURIComponent(text),
                '_blank', 'noopener,noreferrer');
    report('Review your draft and press Send in WhatsApp. No spreadsheet entry was made.');
  };
  form.onsubmit = async event => {
    event.preventDefault();
    if (send.disabled || !validate()) return;
    const body = new FormData(form);
    // Escape spreadsheet formulas before they reach the legacy handler.
    for (const field of fields) {
      const value = field.value.trim();
      body.set(field.name, /^[=+@-]/.test(value) ? "'" + value : value);
      field.readOnly = true;
    }
    send.disabled = draft.disabled = true;
    form.setAttribute('aria-busy','true');
    report('Sending…');
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    try {
      const response = await fetch(form.action, {method:'POST',body,signal:controller.signal});
      const result = await response.json();
      if (!response.ok || result?.result !== 'success') throw new Error('Unconfirmed write');
      form.reset();
      report('Thank you! Your message was saved.', true);
    } catch {
      report('I couldn’t confirm delivery. Your message is still here. You can also use email or WhatsApp.');
    } finally {
      clearTimeout(timer);
      fields.forEach(field => field.readOnly = false);
      send.disabled = draft.disabled = false;
      form.removeAttribute('aria-busy');
    }
  };
  form.hidden = false;
})();
