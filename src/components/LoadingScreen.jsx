import React from 'react';
export default function LoadingScreen({text='Finding your next escape…'}){return <div className="loading" role="status"><span className="loading-orbit"/><p>{text}</p></div>}
