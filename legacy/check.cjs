// Minimal DOM stubs for renderer and input regression checks. No browser emulation.
const source=require('node:fs').readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
console.log(new Function(`let els={},raf,window={addEventListener(k,f){this[k]=f}},navigator={language:'en'},devicePixelRatio=1,matchMedia=()=>({matches:true}),ResizeObserver=class{observe(){}}
function requestAnimationFrame(f){raf=f;return 1}
function el(){return {clientWidth:390,clientHeight:465,style:{setProperty(){}},classList:{toggle(){}},append(){},set innerHTML(s){this.firstChild=el();this.lastChild=el()},setAttribute(){},click(){this.onclick()},setPointerCapture(){},toDataURL(){},getContext(){return {createImageData(w,h){return {data:new Uint8ClampedArray(w*h*4)}},putImageData(p){this.p=p},fillText(){},fillRect(){}}}}}
let document={documentElement:{},createElement:el,querySelector:s=>els[s]??=el()}
document.querySelector('#light').value=-65
`+source+`
function check(b){if(!b)throw Error("test failed")}
for(let i=0;i<5;i++){
 let pixels=new Uint8ClampedArray(400*140*4)
 render(pixels,400,140,i,.38,200,70,-.34,0,0,-.65)
 check(pixels.filter((v,j)=>j%4===3&&v===255).length>9000)
}
raf(1)
let initial=rx; $("#flip").click();check(Math.abs(rx-initial-Math.PI)<.001);reset();check(rx===initial)
buttons.forEach((e,i)=>{e.click();raf(1);check(item===i)})
$('#compare').click();raf(2);check(all)
canvas.onpointerdown({offsetY:145});raf(3);check(item===1&&!all)
$('#lang').click();check($('h1').textContent==='極光')
let ev={pointerId:2,clientX:50,clientY:10}
canvas.onpointerdown(ev);canvas.onpointermove({...ev,clientX:90});check(ry>0)
canvas.onpointerdown({...ev,pointerId:1});canvas.onpointermove({...ev,clientX:130});check(zoom===2&&x>0)
$('#reset').click();check(!x&&zoom===1&&ry===0)
$('#macro').click();check(pan&&zoom>3);raf(4)
window.keydown({key:'r'});check(!pan&&zoom===1)
return 'pass'`)())
