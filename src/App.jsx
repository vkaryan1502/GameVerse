import React,{lazy,Suspense,useEffect} from 'react';
import {Routes,Route,useLocation} from 'react-router-dom';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
import LoadingScreen from './components/LoadingScreen';
const Home=lazy(()=>import('./pages/Home')),Games=lazy(()=>import('./pages/Games')),GamePage=lazy(()=>import('./pages/GamePage')),Categories=lazy(()=>import('./pages/Categories')),About=lazy(()=>import('./pages/About')),Library=lazy(()=>import('./pages/Library')),NotFound=lazy(()=>import('./pages/NotFound'));
export default function App(){const {pathname}=useLocation();useEffect(()=>{window.scrollTo(0,0)},[pathname]);return <><a className="skip-link" href="#main">Skip to content</a><Navbar/><main id="main"><Suspense fallback={<LoadingScreen/>}><Routes><Route path="/" element={<Home/>}/><Route path="/games" element={<Games/>}/><Route path="/games/:id" element={<GamePage/>}/><Route path="/categories" element={<Categories/>}/><Route path="/popular" element={<Games collection="popular"/>}/><Route path="/new" element={<Games collection="new"/>}/><Route path="/library" element={<Library/>}/><Route path="/about" element={<About/>}/><Route path="*" element={<NotFound/>}/></Routes></Suspense></main><Footer/></>}
