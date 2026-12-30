// gcc -O3 -march=native -ffast-math -shared -fPIC tubo.c -o tubo.so -lm
#include <math.h>
// p = x,y,raggio(px),profondita',raggio(3D) per punto; D = profondita' del corpo: cio' che sta dietro o dentro non si disegna
// catena di capsule con raggio variabile, ombreggiata con una matcap 256x256 BGR; uscita BGRA premoltiplicata
void tubo(unsigned char*out,int w,int h,const float*p,int n,const unsigned char*mc,const float*D){
 float ax=1e9,ay=1e9,cx=-1e9,cy=-1e9;for(int i=0;i<n;i++){const float*a=p+5*i;ax=fminf(ax,a[0]-a[2]);ay=fminf(ay,a[1]-a[2]);cx=fmaxf(cx,a[0]+a[2]);cy=fmaxf(cy,a[1]+a[2]);}
 int X0=fmaxf(0,ax-2),Y0=fmaxf(0,ay-2),X1=fminf(w,cx+3),Y1=fminf(h,cy+3);   // solo il riquadro che serve
 for(int y=Y0;y<Y1;y++)for(int x=X0;x<X1;x++){
  float bd=1e9,bx=0,by=0,br=1,dep=0;
  for(int i=0;i<n-1;i++){const float*a=p+5*i,*b=a+5;float vx=b[0]-a[0],vy=b[1]-a[1],L=vx*vx+vy*vy+1e-6f;
   float t=((x-a[0])*vx+(y-a[1])*vy)/L;t=t<0?0:t>1?1:t;float dx=x-a[0]-t*vx,dy=y-a[1]-t*vy,r=a[2]+t*(b[2]-a[2]);
   float d=sqrtf(dx*dx+dy*dy)-r;if(d<bd){bd=d;bx=dx/r;by=dy/r;br=r;dep=a[3]+t*(b[3]-a[3])-(a[4]+t*(b[4]-a[4]))*sqrtf(fmaxf(0.f,1-bx*bx-by*by));}}
  float c=.5f-bd;if(c<=0)continue;if(c>1)c=1;
  {float v=(D[y*w+x]-dep)/.12f+.5f;if(v<=0)continue;if(v<1)c*=v;}
  float m=sqrtf(bx*bx+by*by);if(m>.985f){bx*=.985f/m;by*=.985f/m;}
  int u=128+126*bx,v=128+126*by;const unsigned char*q=mc+3*(v*256+u);unsigned char*o=out+4*(y*w+x);
  float ia=1-c;for(int k=0;k<3;k++)o[k]=q[k]*c+o[k]*ia;o[3]=255*c+o[3]*ia;}
}
