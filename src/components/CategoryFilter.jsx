import React from 'react';
import {categories} from '../data/games';
import Icon from './Icon';
export default function CategoryFilter({value,onChange}){return <div className="category-pills" aria-label="Filter by category">{categories.map(c=><button className={'category-pill '+(value===c.name?'active':'')} key={c.name} onClick={()=>onChange(c.name)} aria-pressed={value===c.name}><Icon name={c.icon} size={15}/>{c.name}</button>)}</div>}
