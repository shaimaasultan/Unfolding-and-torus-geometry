/* Independent trajectory; reference zeros are used only after crossings. */
var EX_busy=false,EX_cross=[];
function EX_at(q,A,u0,v0){
 var u=u0+A*q,v=v0+q;
 var b=Math.atan2(Math.sin(u/2)/Math.sqrt((LT_R+1)/(LT_R-1)),Math.cos(u/2))/Math.PI;
 b-=Math.floor(b);
 var a=v/(2*Math.PI);a-=Math.floor(a);
 var y=LT_Y(a,b);
 return {q:q,a:a,b:b,xyz:LT_point(a,b),re:y[0],im:y[1]};
}
function EX_find(A,u0,v0,turns){
 var end=2*Math.PI*turns,N=Math.ceil(800*turns*(1+Math.abs(A))),out=[],prev=EX_at(0,A,u0,v0);
 for(var i=1;i<=N;i++){
  var cur=EX_at(end*i/N,A,u0,v0);
  if((prev.re-.5)*(cur.re-.5)<0){
   var lo=prev.q,hi=cur.q,fl=prev.re-.5;
   for(var k=0;k<45;k++){
    var mid=(lo+hi)/2,fm=EX_at(mid,A,u0,v0).re-.5;
    if((fm>0)===(fl>0)){lo=mid;fl=fm;}else hi=mid;
   }
   var p=EX_at((lo+hi)/2,A,u0,v0);
   if(Math.abs(p.re-.5)<1e-5&&Math.abs(p.im)<1e6&&(!out.length||p.q-out[out.length-1].q>1e-7))out.push(p);
  }
  prev=cur;
 }
 return out;
}
function EX_select(){
 var k=Math.round(ggbApplet.getValue('cross_index'))-1,p=EX_cross[k];
 ggbApplet.setValue('cross_valid',p?1:0);
 if(!p)return;
 ggbApplet.setValue('cross_q',p.q);ggbApplet.setValue('cross_t',p.im);
 // Reference list injected by the builder; it never enters EX_find.
 var best=Infinity,nearest=0;
 for(var n=0;n<EX_zeros.length;n++){
  var delta=Math.abs(Math.abs(p.im)-EX_zeros[n]);if(delta<best){best=delta;nearest=EX_zeros[n];}
 }
 ggbApplet.setValue('near_zero',p.im<0?-nearest:nearest);ggbApplet.setValue('height_gap',best);
 ggbApplet.setValue('comparison_valid',Math.abs(p.im)<=EX_zeros[EX_zeros.length-1]?1:0);
}
function EX_rebuild(){
 if(EX_busy)return;EX_busy=true;
 try{
  EX_cross=EX_find(ggbApplet.getValue('A'),ggbApplet.getValue('u_start'),ggbApplet.getValue('v_start'),ggbApplet.getValue('turns'));
  ggbApplet.setRepaintingActive(false);
  var list3=EX_cross.map(function(p){return '('+p.xyz.map(function(x){return x.toFixed(12);}).join(',')+')';}).join(',');
  var list2=EX_cross.map(function(p){return '(0.5,'+p.im.toFixed(12)+')';}).join(',');
  ggbApplet.evalCommand('Crossings3D={'+list3+'}');ggbApplet.evalCommand('Crossings2D={'+list2+'}');
  ggbApplet.setColor('Crossings3D',225,110,20);ggbApplet.setColor('Crossings2D',225,110,20);
  ggbApplet.setPointSize('Crossings3D',4);ggbApplet.setPointSize('Crossings2D',4);
  ggbApplet.setValue('cross_count',EX_cross.length);EX_select();
 }finally{ggbApplet.setRepaintingActive(true);EX_busy=false;}
}
function ggbOnInit(){
 ['A','u_start','v_start','turns'].forEach(function(n){ggbApplet.registerObjectUpdateListener(n,'EX_rebuild');});
 ggbApplet.registerObjectUpdateListener('cross_index','EX_select');EX_rebuild();
}
