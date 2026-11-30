// hero slider (home page only)
const slides = [...document.querySelectorAll('.slides img')], dots = document.querySelector('.dots');
if (slides.length) {
  let cur = 0, timer;
  slides.forEach((_, i) => { const b = document.createElement('button'); b.setAttribute('aria-label', 'Slide ' + (i + 1)); b.onclick = () => go(i); dots.append(b); });
  function go(i) { slides[cur].classList.remove('on'); dots.children[cur].classList.remove('on'); cur = i; slides[cur].classList.add('on'); dots.children[cur].classList.add('on'); clearInterval(timer); timer = setInterval(() => go((cur + 1) % slides.length), 6000); }
  go(0);
}

// mobile menu
const mb = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
mb.onclick = () => { const o = nav.classList.toggle('open'); mb.setAttribute('aria-expanded', o); };
nav.addEventListener('click', e => { if (e.target.closest('a')) { nav.classList.remove('open'); mb.setAttribute('aria-expanded', false); } });

// gallery lightbox
const lb = document.getElementById('lb');
document.querySelectorAll('[data-lightbox]').forEach(g => g.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a) return;
  e.preventDefault(); lb.querySelector('img').src = a.href; lb.classList.add('on');
}));
lb.onclick = () => lb.classList.remove('on');
addEventListener('keydown', e => { if (e.key === 'Escape') lb.classList.remove('on'); });

// enquiry form: a static site has no server, so it opens WhatsApp with the message filled in
const form = document.getElementById('enquiry');
if (form) form.addEventListener('submit', e => {
  e.preventDefault();
  const f = new FormData(form);
  const text = 'Enquiry from website\nName: ' + f.get('userName') + '\nPhone: ' + f.get('userPhone') +
    '\nEmail: ' + (f.get('userEmail') || '-') + '\nSubject: ' + f.get('userSubject') + '\n\n' + f.get('userMessage');
  window.open('https://wa.me/919871181494?text=' + encodeURIComponent(text), '_blank', 'noopener');
});

// reveal on scroll
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
document.querySelectorAll('.rv').forEach(el => io.observe(el));
