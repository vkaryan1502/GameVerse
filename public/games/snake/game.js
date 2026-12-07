import {canvasBoard,buttons} from '../common/shell.js';
import {snakeStep} from '../common/logic.js';
export function mount(api){const{canvas,ctx}=canvasBoard(api),size=20,cell=25;let snake,dir,nextDir,food,score=0,elapsed=0,turned=false;
 const spawn=()=>{const free=[];for(let y=0;y<size;y++)for(let x=0;x<size;x++)if(!snake.some(p=>p.x===x&&p.y===y))free.push({x,y});food=free[Math.floor(Math.random()*free.length)]};
 api.onStart=()=>{snake=[{x:7,y:10},{x:6,y:10},{x:5,y:10}];dir=nextDir={x:1,y:0};turned=false;score=0;elapsed=0;spawn();api.metric('SCORE',0);api.banner('A little focus. One more bite.')};
 const directions={up:{x:0,y:-1},down:{x:0,y:1},left:{x:-1,y:0},right:{x:1,y:0}};
 function turn(name){const d=directions[name];if(!d||turned||d.x===-dir.x&&d.y===-dir.y)return;nextDir=d;turned=true}
 api.onKey=e=>turn({ArrowUp:'up',KeyW:'up',ArrowDown:'down',KeyS:'down',ArrowLeft:'left',KeyA:'left',ArrowRight:'right',KeyD:'right'}[e.code]);
 buttons(api,[['←','left'],['↑','up'],['↓','down'],['→','right']],turn);
 let touch;canvas.addEventListener('touchstart',e=>{touch=e.touches[0];e.preventDefault()},{passive:false});canvas.addEventListener('touchend',e=>{if(!touch||api.mode!=='playing')return;const dx=e.changedTouches[0].clientX-touch.clientX,dy=e.changedTouches[0].clientY-touch.clientY;if(Math.hypot(dx,dy)>15)turn(Math.abs(dx)>Math.abs(dy)?dx>0?'right':'left':dy>0?'down':'up')});
 api.tick=dt=>{elapsed+=dt;const speed=Math.max(.07,.16-score*.004);if(elapsed<speed)return;elapsed-=speed;dir=nextDir;turned=false;const result=snakeStep(snake,dir,food,size);if(result.dead){api.finish('End of the trail.',score,'A good run. There’s always one more bite.');return}snake=result.snake;if(result.ate){score++;api.metric('SCORE',score);api.beep(440+score*12);if(snake.length===size*size){api.finish('The perfect trail.',score,'Every square is yours.');return}spawn()}};
 api.draw=()=>{ctx.fillStyle='#101f26';ctx.fillRect(0,0,500,500);ctx.strokeStyle='#a3c3940b';ctx.lineWidth=1;for(let i=0;i<=size;i++){ctx.beginPath();ctx.moveTo(i*cell,0);ctx.lineTo(i*cell,500);ctx.moveTo(0,i*cell);ctx.lineTo(500,i*cell);ctx.stroke()}if(!snake)return;ctx.shadowColor='#e4ad7f';ctx.shadowBlur=17;ctx.fillStyle='#e4ad7f';ctx.beginPath();ctx.arc(food.x*cell+12.5,food.y*cell+12.5,7.5,0,Math.PI*2);ctx.fill();ctx.shadowBlur=0;snake.forEach((p,i)=>{ctx.fillStyle=i===0?'#d3e7a4':i%2?'#8db883':'#9ac68b';ctx.beginPath();ctx.roundRect(p.x*cell+2,p.y*cell+2,21,21,5);ctx.fill();if(!i){ctx.fillStyle='#1c3b30';const ex=dir.x===1?17:dir.x===-1?7:8,ey=dir.y===1?17:dir.y===-1?7:8;ctx.fillRect(p.x*cell+ex,p.y*cell+ey,3,3);ctx.fillRect(p.x*cell+(dir.x?ex:16),p.y*cell+(dir.x?16:ey),3,3)}})};
 api.note('<kbd>WASD</kbd> or <kbd>arrows</kbd> to steer · Swipe or tap on mobile');api.onStart();
}
