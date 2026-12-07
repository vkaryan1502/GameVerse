/* Run with: node verify.cjs. Tests the real simulation in a DOM/canvas shim. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const elements=new Map();
const gradient={addColorStop(){}};
const context=new Proxy({createLinearGradient:()=>gradient,createRadialGradient:()=>gradient},{get:(o,k)=>o[k]||(()=>{})});
function element(id){if(!elements.has(id))elements.set(id,{id,style:{},className:'',textContent:'',innerHTML:'',value:'normal',getContext:()=>context,matches:()=>false});return elements.get(id)}
const sandbox={console,Math,Set,Map,Float32Array,JSON,innerWidth:1280,innerHeight:720,document:{getElementById:element,createElement:()=>({getContext:()=>context}),querySelectorAll:()=>[],addEventListener(){},hidden:false},window:{},addEventListener(){},requestAnimationFrame(){},setTimeout(){},setInterval(){},performance};
vm.createContext(sandbox);vm.runInContext(fs.readFileSync(__dirname+'/game.js','utf8'),sandbox);
sandbox.assert=assert;
vm.runInContext(`
function check(v,message){assert.ok(v,message)}
function reachable(a,b){return Math.floor(a.x)===Math.floor(b.x)&&Math.floor(a.y)===Math.floor(b.y)||findPath(a,b).length>0}
// Randomized generation: initially accessible keys, all rooms after unlocking,
// no back-door bypass into locked chambers and a valid artifact-to-exit route.
for(let seed=0;seed<100;seed++){
 newGame();
 const start={x:17.5,y:32.7};
 for(const k of objects.filter(o=>o.type==='key')){check(reachable(start,k),'Required key inaccessible in run '+seed);check(!obstacle(k.x,k.y),'Key collides with furniture')}
 for(const r of [0,3,6,11]){const target={x:9.5+r%4*8,y:9.5+Math.floor(r/4)*8};check(!reachable(start,target),'Locked room bypassed: '+r)}
 for(const d of doors)if(d.lock!=='Master')d.lock=null;
 for(const o of objects.filter(o=>o.type==='puzzle'))check(reachable(start,{x:o.x,y:o.y+1}),'Puzzle unreachable');
 check(!reachable(start,objects.find(o=>o.type==='artifact')),'Vault accessible without master key');
 for(const d of doors)d.lock=null;
 for(let r=0;r<12;r++)check(reachable(start,{x:9.5+r%4*8,y:9.5+Math.floor(r/4)*8}),'Disconnected room '+r);
 check(reachable(objects.find(o=>o.type==='artifact'),objects.find(o=>o.type==='exit')),'No escape route');
 check(new Set(run.bookOrder).size===4&&new Set(run.galleryOrder).size===4,'Duplicate symbol');
 check(run.code.length===3,'Invalid safe code');
}
// Closed doors block line of sight and collision; open doors permit both.
newGame();let door=doors.find(d=>d.x===17&&d.y===29);let a={x:17.5,y:30.5},b={x:17.5,y:28.5};
check(!clearLine(a,b),'Closed door permits vision');check(obstacle(17.5,29.5),'Closed door permits movement');door.open=true;check(clearLine(a,b),'Open door blocks vision');check(!obstacle(17.5,29.5),'Open door blocks movement');
check(!clearLine({x:15.5,y:30.5},{x:15.5,y:27.5}),'Vision crosses wall');
let mover={x:15.5,y:30.2};for(let i=0;i<40;i++)move(mover,0,-.08);check(mover.y>30,'Movement crosses wall');
// Shelf and furniture occlusion.
const shelf=objects.find(o=>o.type==='shelf');check(!clearLine({x:shelf.x-1,y:shelf.y},{x:shelf.x+1,y:shelf.y}),'Sight crosses shelf');
// Real puzzle submissions and protected inventory assembly.
newGame();
for(let p=0;p<3;p++){readClue(['books','dates','symbols'][p]);closePanel();openPuzzle(p);if(p===1)$('code').value=run.code;else puzzleInput=(p===0?run.bookOrder:run.galleryOrder).slice();$('submit').onclick();check(run.fragments[p],'Puzzle did not award fragment')}
check(run.puzzles===3&&!run.master,'Master key assembled prematurely');inventory();$('combine').onclick();check(run.master,'Master key not assembled');closePanel();
const beforeKeys=run.keys.length;run.bag=Array.from({length:8},()=>({type:'bottle',count:5}));const quest=objects.find(o=>o.type==='key');player.x=quest.x;player.y=quest.y;interact();check(run.keys.length===beforeKeys+1,'Full bag blocked quest item');
// Master is essential at every treasure-room entrance.
newGame();door=doors.find(d=>d.rooms.includes(6));door.lock='Master';player.x=door.x+.5;player.y=door.y+1.5;interact();check(!door.open,'Vault opened with no master');run.fragments=[true,true,true];interact();check(!door.open,'Raw fragments opened vault');run.master=true;interact();check(door.open,'Master key failed to open vault');
// Victory requires artifact and extraction; restart resets everything.
newGame();player.x=17.5;player.y=35.2;update(.01);check(mode==='playing','Escape won without artifact');run.artifact=true;update(.01);check(mode==='won','Artifact extraction did not win');newGame();check(!run.artifact&&!run.master&&run.fragments.every(v=>!v)&&run.keys.length===0&&run.puzzles===0&&guards.every(g=>g.state==='patrol'),'Restart leaked state');
// A noise event makes a guard investigate its origin, not the player.
let guard=guards[4];player.x=8;player.y=31.5;const soundPoint={x:guard.x-2,y:guard.y};emitNoise(soundPoint.x,soundPoint.y,8);guardAI(guard,.1);check(guard.state==='investigate','Guard ignored sound');check(guard.target.x===soundPoint.x,'Guard learned player position from sound');
// Contact loss leads through search and return, rather than omniscience.
sounds=[];guard.state='chase';guard.timer=.01;guard.lastSeen={x:30.5,y:31.5};guard.target={...guard.lastSeen};player.x=8;player.y=31.5;guardAI(guard,.1);check(guard.state==='search','Guard failed to search last position');guard.timer=.01;guardAI(guard,.1);check(['return','patrol'].includes(guard.state),'Guard failed to return');
// Projectiles collide with walls and closed doors, but pass through open doors.
newGame();door=doors.find(d=>d.x===17&&d.y===29);player.x=8;player.y=31.5;guards=[];
bullets=[{x:17.5,y:30.5,vx:0,vy:-11,life:1.4}];for(let i=0;i<5;i++)update(.04);check(bullets.length===0,'Bullet crossed closed door');
door.open=true;bullets=[{x:17.5,y:30.5,vx:0,vy:-11,life:1.4}];for(let i=0;i<5;i++)update(.04);check(bullets.length===1&&bullets[0].y<29,'Bullet failed to cross open door');
bullets=[{x:15.5,y:30.5,vx:0,vy:-11,life:1.4}];for(let i=0;i<5;i++)update(.04);check(bullets.length===0,'Bullet crossed solid wall');
newGame();const vase=objects.find(o=>o.type==='vase');breakObject(vase);const shards=glass.length;breakObject(vase);check(vase.removed&&glass.length===shards,'Vase can be broken repeatedly');
const bottles=run.bag.find(o=>o.type==='bottle').count;throwBottle();check(run.distractions===1&&run.bag.find(o=>o.type==='bottle').count===bottles-1,'Bottle consumption failed');
// Render pass must execute with every procedural sprite and active projectile.
newGame();render();for(const type of ['tree','guard','shelf','wardrobe','table','bed','lamp','puzzle','artifact','vase','key','note','bottle','heal','exit','glass'])spriteImage(type);
console.log('PASS: 100 randomized worlds; progression; door, wall & furniture collision; three puzzle submissions; protected inventory; master-key gating; sound investigation; contact loss; restart; victory; renderer.');
`,sandbox);
