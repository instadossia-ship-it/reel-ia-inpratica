// Fuochi d'artificio a particelle: resistenza dell'aria, gravita', scie, sfarfallio. Accumula luce (float BGR) in out.
#include <math.h>
#include <stdlib.h>
static float H1(unsigned s){s^=s>>16;s*=0x45d9f3bu;s^=s>>16;s*=0x45d9f3bu;s^=s>>16;return (s&0xffffff)/16777216.f;}
static void splat(float*o,int w,int h,float x,float y,float r,const float*c,float e){
 if(e<.002f)return;int R=(int)(r*2.6f)+1,x0=(int)floorf(x),y0=(int)floorf(y);float q=1/(2*r*r),n=e/(r*r);
 for(int j=-R;j<=R;j++){int yy=y0+j;if(yy<0||yy>=h)continue;for(int i=-R;i<=R;i++){int xx=x0+i;if(xx<0||xx>=w)continue;
  float dx=xx+.5f-x,dy=yy+.5f-y,g=n*expf(-(dx*dx+dy*dy)*q);float*p=o+3*(yy*w+xx);p[0]+=c[0]*g;p[1]+=c[1]*g;p[2]+=c[2]*g;}}}
// tipo 0 peonia, 1 crisantemo (scie lunghe), 2 salice dorato, 3 scintillante
void scoppio(float*o,int w,int h,float a,float cx,float cy,float R,int tipo,int seme,const float*c1,const float*c2,int n){
 float life=tipo==2?3.1f:tipo==1?2.2f:tipo==3?2.3f:1.75f, k=tipo==2?1.7f:2.5f, g=tipo==2?.42f:.27f, tr=tipo==2?.62f:tipo==1?.40f:tipo==3?.16f:.17f; int S=tipo==2?80:tipo==1?64:40;
 if(a<0||a>life+.5f)return;
 if(a<.13f){float w1[3]={1,1,1};float e=(1-a/.13f);splat(o,w,h,cx,cy,R*.045f,w1,e*R*R*.0022f);}
 for(int i=0;i<n;i++){unsigned s=seme*7919u+i*31u;
  // direzioni uniformi sulla sfera: i bordi risultano piu' densi, come nella realta'
  float z=2*(i+.5f)/n-1+ (H1(s)-.5f)*.30f,ph=i*2.39996f+(H1(s+1)-.5f)*1.1f+seme;if(z>1)z=2-z;if(z<-1)z=-2-z;float q=sqrtf(1-z*z);
  float sp=R*(.84f+.24f*H1(s+2));if(i%4==0&&tipo!=2)sp*=.55f;float vx=sp*q*cosf(ph),vy=sp*z,vz=q*sinf(ph);
  float L=life*(.72f+.34f*H1(s+3)); const float*C=(i%4==0)?c2:c1;
  for(int j=0;j<S;j++){float b=a-tr*j/(S-1);if(b<0)break;float u=b/L;if(u>1)continue;
   float d=(1-expf(-k*b)); float x=cx+vx*d,y=cy+vy*d+R*g*(b-(1-expf(-k*b))/k)*1.25f; x+=R*.02f*b*b;
   float pr=1+.22f*vz*d; x=cx+(x-cx)*pr;
   float br=powf(1-u,tipo==2?1.1f:1.5f)*(j?.42f*powf(1-(float)j/S,1.8f):1.f);
   br*=.12f+.88f*fminf(1,a/.24f)*fminf(1,a/.24f);   // all'inizio le scintille sono tutte ammassate: niente palla bianca
   if(tipo==3&&u>.35f)br*=H1(s+(unsigned)(b*24)*77u)>.55f?1.9f:.12f; else if(u>.6f)br*=.55f+.6f*H1(s+(unsigned)(b*30)*13u);
   float hot=expf(-7*b);float c[3];for(int m=0;m<3;m++){float base=C[m]*(1-hot)+hot*1.1f; c[m]=base;}
   if(j){float em=fminf(1,j/(float)S*1.2f);c[0]*=1-.55f*em;c[1]*=1-.25f*em;}   // la scia si raffredda verso l'arancio
   splat(o,w,h,x,y,(j?.75f:1.05f)*(R/150.f)*.5f+.58f,c,br*(j?1.9f*22/S:3.6f));}}
}
// razzo che sale: a tra 0 e T
void razzo(float*o,int w,int h,float a,float T,float x0,float y0,float x1,float y1,int seme){
 if(a<0||a>T+.5f)return;float c[3]={.35f,.72f,1.f};
 for(int j=0;j<120;j++){float b=a-j*.0042f;if(b<0||b>T)continue;float p=b/T,e=1-(1-p)*(1-p);float x=x0+(x1-x0)*e+2.2f*sinf(b*23+seme)*(1-p),y=y0+(y1-y0)*e;float age=a-b;
  splat(o,w,h,x+(H1(seme+j*3+(int)(b*60))-.5f)*(2+age*26),y+age*34*H1(j*7+seme),.8f,c,(j?.55f:3.f)*expf(-5*age)*(1-.4f*p));}
}
