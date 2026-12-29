import streamlit as st

st.set_page_config(page_title="메뉴 주문대", layout="centered")

st.markdown("""<style>
header[data-testid="stHeader"], footer {display:none}
.block-container {padding:0; max-width:100%}
iframe {height:100dvh !important}
</style>""", unsafe_allow_html=True)

HTML = r'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>메뉴 주문대</title>
<meta name="claude:search" content="메뉴를 직접 적어 등록하고, 손님이 학번과 이름을 적은 뒤 메뉴를 눌러 1개씩 주문하는 간단한 주문 페이지. 매점이나 학교 부스의 주문서처럼 쓸 수 있다.">
<link href="https://fonts.googleapis.com/css2?family=Jua&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light;--bg:#f2f3f5;--card:#fff;--ink:#1c1f26;--sub:#6b7280;--line:#dde0e5;--top:#24272e;--pt:#d9363e;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;--bg:#131418;--card:#1f2127;--ink:#f1f2f4;--sub:#a1a6b0;--line:#363943;--top:#2b2e37;--pt:#e8555c}}
:root[data-theme="dark"]{color-scheme:dark;--bg:#131418;--card:#1f2127;--ink:#f1f2f4;--sub:#a1a6b0;--line:#363943;--top:#2b2e37;--pt:#e8555c}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}
header{background:var(--top);color:#fff;padding:14px 16px}
main{max-width:520px;margin:auto;padding:14px 14px 130px}
h1,h2{font-family:Jua,system-ui,sans-serif;font-weight:400;margin:0}
h1{font-size:1.5rem;max-width:520px;margin:auto}
h2{font-size:1.15rem;margin:20px 0 8px}
.row{display:flex;gap:8px}
input{flex:1;min-width:0;font:inherit;padding:11px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:inherit}
button{font:inherit;border:1px solid var(--line);border-radius:10px;padding:9px 14px;background:var(--card);color:var(--ink);cursor:pointer}
#list{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#list>p{grid-column:1/-1;color:var(--sub)}
.item{position:relative;background:var(--card);border:2px solid var(--line);border-radius:14px;overflow:hidden}
.item.on{border-color:var(--pt)}
.order{width:100%;min-height:104px;border:0;border-radius:0;font:1.25rem Jua,system-ui,sans-serif;word-break:break-all}
.badge{position:absolute;top:6px;right:8px;background:var(--pt);color:#fff;border-radius:99px;padding:0 9px;font-weight:700;pointer-events:none}
.tools{display:flex;border-top:1px solid var(--line)}
.tools button{flex:1;border:0;border-radius:0;color:var(--sub);font-size:.85rem}
footer{position:fixed;left:0;right:0;bottom:0;background:var(--card);border-top:1px solid var(--line);padding:10px 14px calc(10px + env(safe-area-inset-bottom,0px))}
footer div{max-width:492px;margin:auto;display:flex;gap:10px;align-items:center}
#msg{flex:1;margin:0;font-weight:700}
#next{background:var(--pt);border-color:var(--pt);color:#fff;font:1.15rem Jua,system-ui,sans-serif;padding:14px 22px}
details{margin-top:22px}
summary{cursor:pointer;color:var(--sub);margin-bottom:8px}
ul{padding:0;margin:0;list-style:none}
li{display:flex;justify-content:space-between;gap:8px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line)}
#done{position:fixed;inset:0;z-index:5;background:var(--bg);display:flex;flex-direction:column;gap:12px;padding:calc(16px + env(safe-area-inset-top,0px)) 16px calc(16px + env(safe-area-inset-bottom,0px))}
#done[hidden]{display:none}
#done h2{margin:0;font-size:2rem;text-align:center}
#boxes{flex:1;min-height:0;overflow:auto;display:grid;gap:8px;align-content:start}
#boxes>p{grid-column:1/-1;text-align:center;color:var(--sub)}
.ticket{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;word-break:break-all}
.ticket h3{margin:0;padding:.4em .5em;background:var(--top);color:#fff;font:1.1em Jua,system-ui,sans-serif}
.ticket h3 small{display:block;font:.7em system-ui,sans-serif;opacity:.8}
.ticket ul{flex:1;padding:.2em .5em}
.ticket button{border:0;border-radius:0;background:var(--pt);color:#fff;font-size:1em;padding:.5em}
#ready{margin:0;text-align:center;font-weight:700;min-height:1.5em}
.ticket li{justify-content:flex-start}
.ticket li span{flex:1}
.ticket li.ok span{text-decoration:line-through;color:var(--sub)}
.ticket .check{flex:none;width:2.6em;height:2.6em;padding:0;border:2px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);font-weight:700}
.ticket li.ok .check{background:#2f7d4a;border-color:#2f7d4a;color:#fff}
</style>
</head>
<body>
<header><h1>메뉴 주문대</h1></header>
<main>
<h2>주문자</h2>
<div class="row"><input id="sid" placeholder="학번" inputmode="numeric" aria-label="학번"><input id="name" placeholder="이름" aria-label="이름"></div>
<h2>메뉴</h2>
<div id="list"></div>
<details id="admin"><summary>메뉴 추가하기</summary>
<div class="row"><input id="menu" placeholder="예: 바나나우유" aria-label="메뉴 이름"><button id="add">메뉴 추가</button></div></details>
<h2>주방</h2>
<button id="board">주문 현황판 보기</button>
</main>
<section id="done" hidden><h2 id="who">주문 현황</h2><div id="boxes"></div><p id="ready" role="status"></p><button id="close">주문 받으러 가기</button></section>
<footer><div><p id="msg" role="status"></p><button id="next">주문 완료</button></div></footer>
<script>
const $=id=>document.getElementById(id);
let data={menus:[],orders:[]};
try{const s=JSON.parse(localStorage.getItem('orderdesk'));if(s&&s.menus)data=s}catch(e){}
const save=()=>{try{localStorage.setItem('orderdesk',JSON.stringify(data))}catch(e){}};
const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!=null)n.textContent=text;if(cls)n.className=cls;return n};
const who=()=>[$('sid').value.trim(),$('name').value.trim()];
const find=(sid,name,menu)=>data.orders.find(o=>o.sid===sid&&o.name===name&&o.menu===menu);

function render(){
  const [sid,name]=who();
  $('list').replaceChildren(...data.menus.map(m=>{
    const o=find(sid,name,m);
    const card=el('div',null,o?'item on':'item'),b=el('button',m,'order'),t=el('div',null,'tools');
    const minus=el('button','−1 빼기'),x=el('button','메뉴 삭제');
    b.onclick=()=>order(m);
    minus.disabled=!o;
    minus.onclick=()=>{if(--o.n<1)data.orders.splice(data.orders.indexOf(o),1);save();$('msg').textContent=`${m} −1개`;render()};
    x.onclick=()=>{data.menus=data.menus.filter(v=>v!==m);save();render()};
    t.append(minus,x);card.append(b,t);
    if(o)card.append(el('span',o.n+'개','badge'));
    return card;
  }));
  if(!data.menus.length){$('list').append(el('p','아직 메뉴가 없어요. 아래 "메뉴 추가하기"에서 적어 주세요.'));$('admin').open=true}
  data.tickets=data.tickets||[];
}
function order(menu){
  const [sid,name]=who();
  if(!sid||!name){$('msg').textContent='학번과 이름을 먼저 적어 주세요.';(sid?$('name'):$('sid')).focus();return}
  let o=find(sid,name,menu);
  if(!o){o={sid,name,menu,n:0};data.orders.push(o)}
  o.n++;save();render();
  $('msg').textContent=`${menu} +1개`;
}
function addMenu(){
  const v=$('menu').value.trim();
  if(v&&!data.menus.includes(v)){data.menus.push(v);save();render()}
  $('menu').value='';
}
$('add').onclick=addMenu;
$('menu').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing)addMenu()};
$('sid').oninput=$('name').oninput=()=>{$('msg').textContent='';render()};
$('next').onclick=()=>{
  const [s,n]=who(),mine=data.orders.filter(o=>o.sid===s&&o.name===n);
  if(!mine.length){$('msg').textContent='담은 메뉴가 없어요.';return}
  data.tickets=data.tickets||[];
  data.tickets.push({sid:s,name:n,items:mine.map(o=>[o.menu,o.n])});
  data.orders=data.orders.filter(o=>!mine.includes(o));
  save();$('sid').value=$('name').value='';$('msg').textContent='';render();showBoard();
};
function showBoard(){
  const list=data.tickets||[],c=list.length;
  $('who').textContent=c?`주문 현황 ${c}건`:'주문 현황';
  $('boxes').style.gridTemplateColumns=`repeat(${c<2?1:c<=4?2:c<=9?3:4},minmax(0,1fr))`;
  $('boxes').style.fontSize=(c<2?1.4:c<=4?1.1:c<=9?.85:.72)+'rem';
  $('boxes').replaceChildren(...list.map(t=>{
    const card=el('div',null,'ticket'),h=el('h3',t.name),ul=el('ul'),b=el('button','완료');
    h.append(el('small',t.sid));
    t.items.forEach(it=>{
      const [m,q,r=0]=it,li=el('li',null,r>=q?'ok':''),k=el('button',r>=q?'✓':r?`${r}/${q}`:'','check');
      k.setAttribute('aria-label',`${m} 준비 체크 ${r}/${q}`);
      k.onclick=()=>{
        it[2]=r>=q?0:r+1;save();showBoard();
        $('ready').textContent=it[2]?`${t.name}님 ${m} 1개 준비됐어요 (${it[2]}/${q})`:`${t.name}님 ${m} 체크를 지웠어요`;
      };
      li.append(k,el('span',m),el('b',q+'개'));ul.append(li);
    });
    b.onclick=()=>{data.tickets.splice(data.tickets.indexOf(t),1);save();showBoard()};
    card.append(h,ul,b);return card;
  }));
  if(!c)$('boxes').append(el('p','들어온 주문이 없어요.'));
  $('done').hidden=false;
}
$('board').onclick=showBoard;
$('close').onclick=()=>{$('ready').textContent='';$('done').hidden=true;$('sid').focus()};
render();
</script>
</body>
</html>
'''

st.iframe(HTML, height=800)
