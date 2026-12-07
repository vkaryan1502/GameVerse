import React from 'react';
import Icon from './Icon';
export default function SearchBar({value,onChange}){return <label className="search-field"><Icon name="search" size={19}/><input type="search" value={value} onChange={e=>onChange(e.target.value)} placeholder="Search games, categories, tags…" aria-label="Search games, categories and tags"/><kbd>⌕</kbd></label>}
