import test from 'node:test';
import assert from 'node:assert/strict';
import {existsSync,readFileSync,readdirSync,statSync} from 'node:fs';
import {join} from 'node:path';
import {games,gameById} from '../src/data/games.js';
import {filterGames} from '../src/utils/catalog.js';
import {snakeStep,createPuzzle,puzzleMoves,puzzleSolved,computerMove,winner} from '../public/games/common/logic.js';

test('Every catalog entry launches a real isolated game with local artwork',()=>{
 assert.equal(games.length,6);assert.equal(new Set(games.map(g=>g.id)).size,6);
 assert.equal(games.filter(g=>g.featured).length,1);assert.equal(gameById('shadow-escape').featured,true);
 for(const game of games){assert.ok(existsSync('public'+game.path),game.path);assert.ok(existsSync('public'+game.thumbnail),game.thumbnail);assert.ok(game.description&&game.controls.length&&game.howTo&&game.tags.length);assert.equal(game.path,'/games/'+game.id+'/play.html')}
 assert.equal(gameById('missing-game'),undefined);
});
test('Existing Shadow Escape gameplay and styling are preserved byte-for-byte',()=>{
 for(const file of ['game.js','style.css'])assert.deepEqual(readFileSync('shadow-escape/'+file),readFileSync('public/games/shadow-escape/'+file));
 assert.match(readFileSync('public/games/shadow-escape/play.html','utf8'),/bridge\.js/);
});
test('Catalog matches title, categories and tags, including empty searches',()=>{
 assert.deepEqual(filterGames(games,{search:'escape'}).map(g=>g.id),['shadow-escape']);
 assert.deepEqual(filterGames(games,{search:'driving'}).map(g=>g.id),['racing']);
 assert.ok(filterGames(games,{category:'Puzzle'}).some(g=>g.id==='shadow-escape'));
 assert.equal(filterGames(games,{category:'Racing'}).length,1);
 assert.equal(filterGames(games,{search:'not-a-game'}).length,0);
 assert.equal(filterGames(games,{search:'   '}).length,6);
 const az=filterGames(games,{sort:'az'});assert.deepEqual(az.map(g=>g.title),games.map(g=>g.title).sort((a,b)=>a.localeCompare(b)));
 const recent=filterGames(games,{sort:'newest'});assert.ok(recent.every((g,i)=>!i||recent[i-1].added>=g.added));
});
test('All generated sliding puzzles are solvable and unsolved',()=>{
 for(let i=0;i<500;i++){const p=createPuzzle();assert.equal(p.length,16);assert.equal(new Set(p).size,16);assert.ok(!puzzleSolved(p));let inversions=0;const nums=p.filter(Boolean);for(let a=0;a<15;a++)for(let b=a+1;b<15;b++)if(nums[a]>nums[b])inversions++;const rowFromBottom=4-Math.floor(p.indexOf(0)/4);assert.equal((inversions+rowFromBottom)%2,1)}
 assert.deepEqual(puzzleMoves(0).sort((a,b)=>a-b),[1,4]);assert.deepEqual(puzzleMoves(15).sort((a,b)=>a-b),[11,14]);
});
test('Snake collision, growth and movement into a vacated tail behave correctly',()=>{
 let s=[{x:2,y:2},{x:1,y:2},{x:0,y:2}];let r=snakeStep(s,{x:1,y:0},{x:3,y:2},20);assert.ok(r.ate);assert.equal(r.snake.length,4);assert.ok(!r.dead);
 r=snakeStep(s,{x:-1,y:0},{x:9,y:9},20);assert.ok(r.dead);
 r=snakeStep([{x:0,y:0}],{x:-1,y:0},{x:9,y:9},20);assert.ok(r.dead);
 r=snakeStep([{x:1,y:1},{x:1,y:2},{x:2,y:2},{x:2,y:1}],{x:1,y:0},{x:9,y:9},20);assert.ok(!r.dead);assert.equal(r.snake.length,4);
});
test('Computer takes a win, prevents a loss, and never returns an occupied square',()=>{
 const win=['O','O',null,'X','X',null,null,null,null];assert.equal(computerMove(win),2);
 const block=['X','X',null,null,'O',null,null,null,null];assert.equal(computerMove(block),2);
 assert.equal(winner(['X','X','X',null,null,null,null,null,null]).mark,'X');
 for(let i=0;i<30;i++){let board=Array(9).fill(null);while(!winner(board)&&board.some(v=>!v)){const free=board.map((v,i)=>v?null:i).filter(v=>v!==null);board[free[Math.floor(Math.random()*free.length)]]='X';if(winner(board)||board.every(Boolean))break;const move=computerMove(board);assert.equal(board[move],null);board[move]='O'}assert.notEqual(winner(board)?.mark,'X')}
});
test('First-party code has no localhost URLs and all games are included in dist',()=>{
 function walk(dir){return readdirSync(dir).flatMap(n=>{const file=join(dir,n);return statSync(file).isDirectory()?walk(file):[file]})}
 assert.ok(existsSync('dist/index.html'),'Run production build before tests');
 for(const file of [...walk('src'),...walk('public')]){if(/\.(js|jsx|html|css|json)$/.test(file))assert.ok(!/https?:\/\/(localhost|127\.0\.0\.1)/.test(readFileSync(file,'utf8')),'Local URL in '+file)}
 // React Router includes an inert localhost base for environments without window.
 // Deployed requests must never reference a development server port.
 for(const file of walk('dist')){if(/\.(js|html|css|json)$/.test(file))assert.ok(!/https?:\/\/(localhost|127\.0\.0\.1):\d/.test(readFileSync(file,'utf8')),'Development URL in '+file)}
 for(const game of games)assert.ok(existsSync('dist'+game.path));
 assert.ok(existsSync('dist/_redirects'));assert.ok(existsSync('netlify.toml'));assert.ok(existsSync('vercel.json'));
});
