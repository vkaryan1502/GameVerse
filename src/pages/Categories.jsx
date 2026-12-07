import React from 'react';
import {Link} from 'react-router-dom';
import {categories,games} from '../data/games';
import Icon from '../components/Icon';
import Seo from '../components/Seo';
export default function Categories(){return <div className="container page"><Seo title="Categories" description="Find your kind of fun. Browse adventure, stealth, racing, puzzle, strategy and arcade games."/><div className="page-heading"><span className="eyebrow">CHOOSE YOUR ADVENTURE</span><h1>What’s your game?</h1><p>A different mood. A different world. Find the one that feels right.</p></div><div className="category-page-grid">{categories.slice(1).map(c=>{const count=games.filter(g=>g.category===c.name||g.tags.includes(c.name)).length;return <Link to={'/games?category='+c.name} className="category-feature" key={c.name}><Icon name={c.icon} size={38}/><h2>{c.name}</h2><p>{c.description}</p><span>{count} {count===1?'game':'games'} to explore <Icon name="arrow" size={18}/></span></Link>})}</div></div>}
