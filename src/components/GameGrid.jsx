import React from 'react';
import GameCard from './GameCard';
export default function GameGrid({games}){return <div className="game-grid">{games.map((game,index)=><GameCard key={game.id} game={game} index={index}/>)}</div>}
