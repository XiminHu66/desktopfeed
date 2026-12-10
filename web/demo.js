const $=id=>document.getElementById(id), key="desktopfeed.public.v1";
const today=()=>new Date().toLocaleDateString("sv-SE");
function fresh(){return {date:today(),tasks:[{text:"整理本周阅读清单",done:false}],memo:"下次打开时，接着读昨天的笔记。",width:"348",offline:false};}
let state;
try{state=JSON.parse(localStorage.getItem(key))||fresh();if(!Array.isArray(state.tasks))state=fresh();}catch{state=fresh();}
function save(){try{localStorage.setItem(key,JSON.stringify(state));}catch{}}
function render(){
  if(state.date!==today()){state.date=today();state.tasks=[];save();}
  $("tasks").replaceChildren();
  for(const task of state.tasks){
    const row=document.createElement("label"),input=document.createElement("input"),label=document.createElement("span");
    input.type="checkbox";input.checked=task.done;input.onchange=()=>{task.done=input.checked;save();};
    label.textContent=task.text;row.append(input,label);$("tasks").append(row);
  }
  $("date").textContent=state.date;$("memo").value=state.memo;$("width").value=state.width;
  $("panel").style.width=state.width+"px";$("offline").checked=state.offline;
  $("status").textContent=state.offline?"已断网 · 保留上次样例快照":"离线可读的固定样例";
}
$("add").onsubmit=e=>{e.preventDefault();const val=$("task").value.trim();if(val){state.tasks.push({text:val,done:false});$("task").value="";save();render();}};
$("memo").oninput=e=>{state.memo=e.target.value;save();};
$("offline").onchange=e=>{state.offline=e.target.checked;save();render();};
$("width").onchange=e=>{state.width=e.target.value;save();render();};
$("reset").onclick=()=>{state=fresh();save();render();};
render();setInterval(()=>{if(state.date!==today())render();},15000);
fetch("./sample.json").then(r=>{if(!r.ok)throw Error();return r.json();}).then(rows=>{
 for(const q of rows){const tr=document.createElement("tr");const pct=(q.price/q.previous-1)*100;
 for(const value of [q.symbol,q.open.toFixed(2),q.price.toFixed(2),(pct>0?"+":"")+pct.toFixed(2)+"%"]){const td=document.createElement("td");td.textContent=value;tr.append(td);}
 tr.lastChild.className=pct>=0?"up":"down";$("quotes").append(tr);}
}).catch(()=>{$("status").textContent="样例快照读取失败，请刷新。";});
