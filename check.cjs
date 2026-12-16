// Real Three.js scene and input state with stubbed DOM and WebGL output.
const [lib,app]=require("node:fs").readFileSync("index.html","utf8").split("<script>").slice(1).map(s=>s.split("</script>")[0])
const T=new Function("let module={exports:{}},exports=module.exports;"+lib+";return module.exports")()
const mock="let els={},raf,window={addEventListener(k,f){this[k]=f}},navigator={language:'en'},devicePixelRatio=1,matchMedia=()=>({matches:true}),ResizeObserver=class{observe(){}}\nfunction requestAnimationFrame(f){raf=f;return 1}\nfunction el(){return {clientWidth:390,clientHeight:465,style:{setProperty(){}},classList:{toggle(){}},append(){},set innerHTML(s){this.firstChild=el();this.lastChild=el()},setAttribute(){},click(){this.onclick()},setPointerCapture(){},toDataURL(){},getContext(){return {createImageData(w,h){return {data:new Uint8ClampedArray(w*h*4)}},putImageData(p){this.p=p},fillText(){},drawImage(){},scale(){},beginPath(){},lineTo(){},stroke(){},arc(){},fill(){},getImageData(){return {}},createLinearGradient(){return {addColorStop(){}}},fillRect(){}}}}}\nlet document={documentElement:{},createElement:el,querySelector:s=>els[s]??=el()}\ndocument.querySelector('#light').value=-65\n\nTHREE.WebGLRenderer=class{setSize(){}render(sc,cam){sc.updateMatrixWorld();cam.updateMatrixWorld();if(!cam.projectionMatrix.elements.every(Number.isFinite))throw Error(\"projection\")}}\nTHREE.PMREMGenerator=class{fromEquirectangular(){return {texture:null}}}\nlet performance={now:()=>1}\n"
const checks=`function check(b){if(!b)throw Error("test failed")}
check(objects.length===5)
for(let group of objects){
 const g=group.children.find(m=>m.name==='Faceted leaf').geometry
 check(g.attributes.normal.normalized&&g.attributes.normal.count===g.attributes.position.count)
 const a=g.attributes.normal.array
 for(let j=0;j<a.length;j+=3)check(Math.abs(Math.hypot(a[j],a[j+1],a[j+2])/32767-1)<.001)
}
for(let o of objects){
 check(o.children.some(m=>m.name==='Miniature'))
 for(let m of o.children){
  const g=m.geometry
  for(let attr of Object.values(g.attributes))check(attr.array.every(Number.isFinite))
  if(g.index)check(g.index.array.every(n=>n<g.attributes.position.count))
  g.computeBoundingBox();check(g.boundingBox.max.x<5&&g.boundingBox.min.x>-5)
 }
}
raf(1)
let initial=rx; $("#flip").click();check(Math.abs(rx-initial-Math.PI)<.001);reset();check(rx===initial)
buttons.forEach((e,i)=>{e.click();raf(1);check(item===i)})
$('#compare').click();raf(2);check(all)
$('#case').click();check(closed);$('#case').click();check(!closed)
canvas.onpointerdown({offsetY:145});raf(3);check(item===1&&!all)
$('#lang').click();check($('h1').textContent==='極光')
let ev={pointerId:2,clientX:50,clientY:10}
canvas.onpointerdown(ev);canvas.onpointermove({...ev,clientX:90});check(ry>0)
canvas.onpointerdown({...ev,pointerId:1});canvas.onpointermove({...ev,clientX:130});check(zoom===2&&x>0)
$('#reset').click();check(!x&&zoom===1&&ry===0)
$('#macro').click();check(pan&&zoom>3);raf(4)
window.keydown({key:'r'});check(!pan&&zoom===1)
`
new Function("THREE",mock+app.split("}\ntry{start()}")[0]+checks+"\n}\nstart()")(T)
console.log("pass")
