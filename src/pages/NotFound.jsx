import React from 'react';
import {Link} from 'react-router-dom';
import Seo from '../components/Seo';
import Icon from '../components/Icon';
export default function NotFound({game=false}){return <div className="container page not-found"><Seo title={game?'Game not found':'Page not found'} description="This part of the verse hasn’t been discovered. Find your next game in the GameVerse library."/><span className="error-number">404</span><span className="eyebrow">A LITTLE OFF THE MAP</span><h1>{game?'That game slipped away.':'You found uncharted territory.'}</h1><p>There’s still a whole world of play waiting for you.</p><Link className="button" to="/games">Back to the games <Icon name="arrow" size={18}/></Link></div>}
