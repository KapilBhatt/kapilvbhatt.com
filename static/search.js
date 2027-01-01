{
  const el = id => document.getElementById(id), q = el('q');
  const plain = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[‘’]/g, "'");
  const groups = [...document.querySelectorAll('#found .group')].map(box => {
    const name = plain(box.querySelector('h2').textContent);
    return { box, rows: [...box.querySelectorAll('li')].map(li => ({ li, text: plain(li.textContent) + ' ' + name })) };
  });
  const run = () => {
    const words = plain(q.value).split(',').map(s => s.split(/\s+/).filter(Boolean)).filter(a => a.length);
    let any = false;
    for (const g of groups) {
      let seen = false;
      for (const r of g.rows) {
        const on = words.some(all => all.every(w => r.text.includes(w)));
        r.li.hidden = !on; seen ||= on;
      }
      g.box.hidden = !seen; any ||= seen;
    }
    el('pick').hidden = words.length > 0; el('found').hidden = !words.length; el('none').hidden = any;
  };
  q.addEventListener('input', run);
  el('find').addEventListener('submit', e => { e.preventDefault(); q.blur(); });
  run();
}
