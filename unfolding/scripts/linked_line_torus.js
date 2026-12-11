/* Numerical level contours of wp'(a+b tau). MIT, Shaimaa Said Soltan. */
var LT_N=160,LT_tau=Math.pow(2,-.25),LT_R=Math.sqrt(1+Math.sqrt(2));
var LT_grid=[],LT_busy=false,LT_paths=[];
function LT_Y(a,b){
 a-=Math.floor(a+.5);b-=Math.floor(b+.5);
 var x=Math.PI*a,y=Math.PI*LT_tau*b;
 var sr=Math.sin(x)*Math.cosh(y),si=Math.cos(x)*Math.sinh(y);
 var cr=Math.cos(x)*Math.cosh(y),ci=-Math.sin(x)*Math.sinh(y);
 var nr=sr*sr+si*si,s3r=sr*(sr*sr-3*si*si),s3i=si*(3*sr*sr-si*si);
 var re=-2*Math.pow(Math.PI,3)*(cr*s3r+ci*s3i)/Math.pow(nr,3);
 var im=-2*Math.pow(Math.PI,3)*(ci*s3r-cr*s3i)/Math.pow(nr,3);
 var Q=Math.exp(-2*Math.PI*LT_tau);
 for(var n=1;n<=20;n++){
  var co=16*Math.pow(Math.PI,3)*n*n*Math.pow(Q,n)/(1-Math.pow(Q,n));
  re+=co*Math.sin(2*n*x)*Math.cosh(2*n*y);
  im+=co*Math.cos(2*n*x)*Math.sinh(2*n*y);
 }
 return [re,im];
}
function LT_point(a,b){
 var u=2*Math.atan2(Math.sqrt((LT_R+1)/(LT_R-1))*Math.sin(Math.PI*b),Math.cos(Math.PI*b));
 var v=2*Math.PI*a;
 return [(LT_R+Math.cos(u))*Math.cos(v),(LT_R+Math.cos(u))*Math.sin(v),Math.sin(u)];
}
function LT_build(level,component=0,iterations=43){
 var N=LT_N,off=.371,N1=N+1,grid=LT_grid[component];
 if(!grid){grid=[];for(var i=0;i<=N;i++)for(var j=0;j<=N;j++)grid[i*N1+j]=LT_Y((i+off)/N,(j+off)/N)[component];LT_grid[component]=grid;}
 // A minute displacement resolves exact grid-vertex coincidences at x=0.
 var target=Math.abs(level)<1e-12?1e-10:level, nodes={},edges=[],adj={};
 function cross(i,j,axis){
  var key=axis+':'+(i%N)+':'+(j%N);
  if(nodes[key])return key;
  var a=(i+off)/N,b=(j+off)/N,da=axis==='h'?1/N:0,db=axis==='v'?1/N:0;
  var lo=0,hi=1,fl=LT_Y(a,b)[component]-target;
  for(var k=0;k<iterations;k++){
   var mid=(lo+hi)/2,fm=LT_Y(a+da*mid,b+db*mid)[component]-target;
   if((fl>0)===(fm>0)){lo=mid;fl=fm;}else hi=mid;
  }
  var t=(lo+hi)/2,aa=a+da*t,bb=b+db*t,Y=LT_Y(aa,bb);
  // Exclude the small unresolved neighborhood of the affine pole.
  var aw=aa-Math.floor(aa+.5),bw=bb-Math.floor(bb+.5);
  if(aw*aw+LT_tau*LT_tau*bw*bw<.00020)return null;
  nodes[key]={xyz:LT_point(aa,bb),a:aa,b:bb,Y:Y};return key;
 }
 function join(k,l){if(!k||!l)return;var id=edges.length;edges.push([k,l]);(adj[k]||(adj[k]=[])).push(id);(adj[l]||(adj[l]=[])).push(id);}
 for(var i=0;i<N;i++)for(var j=0;j<N;j++){
  var f=[grid[i*N1+j]-target,grid[(i+1)*N1+j]-target,grid[(i+1)*N1+j+1]-target,grid[i*N1+j+1]-target],hits=[];
  if((f[0]>0)!==(f[1]>0))hits.push(cross(i,j,'h'));
  if((f[1]>0)!==(f[2]>0))hits.push(cross(i+1,j,'v'));
  if((f[2]>0)!==(f[3]>0))hits.push(cross(i,j+1,'h'));
  if((f[3]>0)!==(f[0]>0))hits.push(cross(i,j,'v'));
  if(hits.length===2)join(hits[0],hits[1]);
  else if(hits.length===4){
   var center=LT_Y((i+off+.5)/N,(j+off+.5)/N)[component]-target;
   if((center>0)===(f[0]>0)){join(hits[0],hits[1]);join(hits[2],hits[3]);}
   else{join(hits[0],hits[3]);join(hits[1],hits[2]);}
  }
 }
 var used={},paths=[];
 function walk(start,eid){var keys=[start],cur=start;
  while(eid!==undefined&&!used[eid]){used[eid]=true;var e=edges[eid];cur=e[0]===cur?e[1]:e[0];keys.push(cur);eid=(adj[cur]||[]).filter(function(n){return !used[n];})[0];}
  if(keys.length>2)paths.push(keys.map(function(k){return nodes[k];}));
 }
 Object.keys(adj).forEach(function(k){if(adj[k].length===1)walk(k,adj[k][0]);});
 for(var n=0;n<edges.length;n++)if(!used[n])walk(edges[n][0],n);
 return paths;
}
function LT_update(){
 if(LT_busy)return;LT_busy=true;
 try{
  var x=ggbApplet.getValue('x_line');LT_paths=LT_build(x);
  ggbApplet.setRepaintingActive(false);
  for(var k=0;k<24;k++){
   var name='Trace'+(k+1),path=LT_paths[k];
   if(path){
    var points=path.map(function(p){return '('+p.xyz.map(function(v){return v.toFixed(12);}).join(',')+')';}).join(',');
    ggbApplet.evalCommand(name+'=PolyLine({'+points+'})');
    ggbApplet.setVisible(name,true);ggbApplet.setColor(name,0,125,135);ggbApplet.setLineThickness(name,5);
    ggbApplet.setAuxiliary(name,true);ggbApplet.setVisible(name, true);
   }else if(ggbApplet.exists(name))ggbApplet.setVisible(name,false);
  }
 }finally{ggbApplet.setRepaintingActive(true);LT_busy=false;}
}
function ggbOnInit(){ggbApplet.registerObjectUpdateListener('x_line','LT_update');LT_update();}
