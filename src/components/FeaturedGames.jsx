import React from 'react';
import {Link} from 'react-router-dom';
import {games} from '../data/games';
import Icon from './Icon';
export default function FeaturedGames(){const game=games.find(g=>g.featured);return <section className="featured-banner"><img src={game.thumbnail} alt="Blackwood Estate under a crescent moon" loading="lazy"/><div className="featured-content"><span className="eyebrow"><Icon name="spark" size={15}/> THE GAMEVERSE ORIGINAL</span><h2>Some secrets are<br/>worth the risk.</h2><p>Enter Blackwood Estate. Outsmart the guards.<br/>Steal the Nocturne. Leave no trace.</p><div className="tag-row"><span>STEALTH</span><span>ADVENTURE</span><span>PUZZLE</span></div><Link className="button" to={'/games/'+game.id+'?play=1'}><Icon name="play" size={16}/> Play Shadow Escape</Link></div><span className="featured-watermark">SHADOW<br/>ESCAPE</span></section>}
