import React,{createContext,useContext,useState} from 'react';
import {readStorage,writeStorage} from '../utils/catalog';
const LibraryContext=createContext(null);
export function LibraryProvider({children}) {
 const [favorites,setFavorites]=useState(()=>readStorage('gv-favorites',[]));
 const [recent,setRecent]=useState(()=>readStorage('gv-recent',[]));
 const toggleFavorite=id=>setFavorites(old=>{const next=old.includes(id)?old.filter(x=>x!==id):[...old,id];writeStorage('gv-favorites',next);return next;});
 const recordPlay=id=>setRecent(old=>{const next=[id,...old.filter(x=>x!==id)].slice(0,12);writeStorage('gv-recent',next);return next;});
 return <LibraryContext.Provider value={{favorites,recent,toggleFavorite,recordPlay}}>{children}</LibraryContext.Provider>;
}
export const useLibrary=()=>useContext(LibraryContext);
