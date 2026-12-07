export function filterGames(games, {search='',category='All games',sort='recommended'}={}) {
  const query=search.trim().toLowerCase();
  const filtered=games.filter(g=>(category==='All games'||g.category===category||g.tags.includes(category))&&(!query||[g.title,g.description,g.category,...g.tags].join(' ').toLowerCase().includes(query)));
  return filtered.sort((a,b)=>sort==='newest'?b.added.localeCompare(a.added)||a.order-b.order:sort==='az'?a.title.localeCompare(b.title):a.order-b.order);
}
export function readStorage(key,fallback) { try { const value=JSON.parse(localStorage.getItem(key));return Array.isArray(value)?value:fallback; } catch { return fallback; } }
export function writeStorage(key,value) { try {localStorage.setItem(key,JSON.stringify(value));} catch { /* Private sessions can deny persistence. */ } }
