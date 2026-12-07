import React from 'react';
import {createRoot} from 'react-dom/client';
import {BrowserRouter} from 'react-router-dom';
import {LibraryProvider} from './context/LibraryContext';
import App from './App';
import './styles/global.css';
class ErrorBoundary extends React.Component {state={error:false};static getDerivedStateFromError(){return {error:true}}componentDidCatch(error){console.error('GameVerse could not render:',error)}render(){return this.state.error?<div className="empty-state"><h1>A small pause in the action.</h1><p>Reload to get back to the games.</p><button className="button" onClick={()=>location.reload()}>Try again</button></div>:this.props.children}}
createRoot(document.getElementById('root')).render(<React.StrictMode><ErrorBoundary><BrowserRouter><LibraryProvider><App/></LibraryProvider></BrowserRouter></ErrorBoundary></React.StrictMode>);
