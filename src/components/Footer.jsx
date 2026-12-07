import React from 'react';
import {Link} from 'react-router-dom';
import {Logo} from './Navbar';
import Icon from './Icon';
export default function Footer(){return <footer><div className="footer-main"><div><Logo/><p>A little escape. A new high score.<br/>Your next favorite game.</p></div><div className="footer-links"><div><h3>EXPLORE</h3><Link to="/games">All games</Link><Link to="/popular">Popular picks</Link><Link to="/new">Recently added</Link></div><div><h3>YOUR VERSE</h3><Link to="/library">My library</Link><Link to="/categories">Categories</Link><Link to="/about">About GameVerse</Link></div></div><div className="footer-note"><Icon name="gamepad" size={32}/><p>No downloads.<br/>No distractions. <span>Just play.</span></p></div></div><div className="footer-bottom"><span>© {new Date().getFullYear()} GameVerse. Made for the love of play.</span><span><i className="status-dot"/> ALL GAMES RUN IN YOUR BROWSER</span></div></footer>}
