/* Small portal adapter. Original game logic remains intact. */
if (parent !== window) {
  const notify = (action, extra={}) => parent.postMessage({channel:'gameverse',action,...extra},location.origin);
  addEventListener('message', event => {
    if(event.source!==parent || event.origin!==location.origin || event.data?.channel!=='gameverse')return;
    const {action,enabled}=event.data;
    if(action==='restart')newGame();
    if(action==='pause'&&mode==='playing')pause();
    if(action==='resume'&&mode==='paused')closePanel();
    if(action==='sound'){soundOn=Boolean(enabled);musicOn=Boolean(enabled);}
    notify('state',{paused:mode==='paused'});
  });
  addEventListener('keydown',event=>{if(event.code==='KeyF'&&mode==='playing'&&!panel&&!event.target.matches('input,select'))interact();});
  let previous='';
  setInterval(()=>{if(previous!==mode){previous=mode;notify('state',{paused:mode==='paused'})}},300);
  notify('ready');
}
