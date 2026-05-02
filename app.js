// Mega menu clicks -> load course list
const mega = document.getElementById('mega');
const results = document.getElementById('results');
function show(html){ results.innerHTML = html; results.classList.add('show'); window.scrollTo({top:results.offsetTop-80, behavior:'smooth'}); }
(mega ? mega.querySelectorAll('a') : []).forEach(a=>a.addEventListener('click', async (e)=>{
  e.preventDefault();
  const slug = a.dataset.cat;
  const r = await fetch(`/category/${slug}`);
  const data = await r.json();
  const list = data.items.length ? `<ul>${data.items.map(x=>`<li>${x}</li>`).join('')}</ul>` : 'Әлі бос.';
  show(`<strong>${a.textContent}</strong>: ${list}`);
}));

// Course cards buttons (reuse data-cat)
document.querySelectorAll('[data-cat]').forEach(btn=>btn.addEventListener('click', async (e)=>{
  e.preventDefault();
  const slug=btn.dataset.cat;
  const r=await fetch(`/category/${slug}`); const data=await r.json();
  const list = data.items.length ? `<ul>${data.items.map(x=>`<li>${x}</li>`).join('')}</ul>` : 'Әлі бос.';
  show(`<strong>${btn.textContent}</strong>: ${list}`);
}));

// Help panel
const helpPanel = document.getElementById('helpPanel');
document.getElementById('btnHelp')?.addEventListener('click', ()=> helpPanel.classList.add('open'));
document.getElementById('closeHelp')?.addEventListener('click', ()=> helpPanel.classList.remove('open'));

// Search
const q = document.getElementById('searchInput');
q?.addEventListener('keydown', async (e)=>{
  if(e.key==='Enter'){
    const term = e.target.value.trim();
    if(!term){ show('Сұрау енгізіңіз.'); return; }
    const r = await fetch(`/api/search?q=${encodeURIComponent(term)}`);
    const data = await r.json();
    if (data.results && data.results.length > 0) {
      const list = `<ul>${data.results.map(x=>`<li><a href="${x.url || '/purchase'}" style="color: #5b8cff; text-decoration: none;">${x.title}</a></li>`).join('')}</ul>`;
      show(`<strong>${term}</strong> үшін нәтижелер: ${list}`);
    } else {
      show(`<strong>${term}</strong> үшін ешнәрсе табылмады.`);
    }
  }
});