import React from 'react';
import {Link} from 'react-router-dom';
import {useLibrary} from '../context/LibraryContext';
import {gameById} from '../data/games';
import GameGrid from '../components/GameGrid';
import SectionHeading from '../components/SectionHeading';
import Seo from '../components/Seo';
import Icon from '../components/Icon';
export default function Library(){const{favorites,recent}=useLibrary();return <div className="container page"><Seo title="My library" description="Your favorite games and recent escapes, saved on this device."/><div className="page-heading"><span className="eyebrow">YOUR CORNER OF THE VERSE</span><h1>The ones you come back to.</h1><p>Your favorites and recently played games, saved in this browser. No account needed.</p></div><SectionHeading title="Saved for another round"/>{favorites.length?<GameGrid games={favorites.map(gameById).filter(Boolean)}/>:<div className="empty-state"><Icon name="heart" size={34}/><h2>Your favorites start here.</h2><p>Tap the heart on a game card to save it for later.</p><Link className="button" to="/games">Discover games <Icon name="arrow" size={17}/></Link></div>}<section className="section"><SectionHeading title="Recently played"/>{recent.length?<GameGrid games={recent.map(gameById).filter(Boolean)}/>:<p className="muted">Launch your first game and it’ll appear here.</p>}</section><p className="privacy-note">Favorites, recent games and high scores stay on your device. Clearing browser storage removes them.</p></div>}
