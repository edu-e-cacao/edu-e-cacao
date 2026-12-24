#include <math.h>
#include <stdlib.h>
#include <string.h>
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float a,float b,float x){float t=cl((x-a)/(b-a));return t*t*(3-2*t);}
/* v: x,y (tela), z(prof) ; n ; col rgb 0..1 srgb ; ao ; mat: 0 fosco 1 brilho 2 emissivo 3 semi */
void ras(const float*v,const float*n,const float*c,const float*ao,const unsigned char*mt,int nt,const int*t,int W,int H,float*zb,float*o,const float*L){
 for(int i=0;i<nt;i++){const int*q=t+3*i;const float*a=v+3*q[0],*b=v+3*q[1],*d=v+3*q[2];
  float ar=(b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]);if(fabsf(ar)<1e-9f)continue;
  float x0=fminf(a[0],fminf(b[0],d[0])),x1=fmaxf(a[0],fmaxf(b[0],d[0])),y0=fminf(a[1],fminf(b[1],d[1])),y1=fmaxf(a[1],fmaxf(b[1],d[1]));
  int X0=(int)ceilf(x0-.5f),X1=(int)floorf(x1-.5f),Y0=(int)ceilf(y0-.5f),Y1=(int)floorf(y1-.5f);if(X0<0)X0=0;if(Y0<0)Y0=0;if(X1>=W)X1=W-1;if(Y1>=H)Y1=H-1;if(X0>X1||Y0>Y1)continue;
  float ia=1/ar;int m=mt[q[0]];
  for(int y=Y0;y<=Y1;y++)for(int x=X0;x<=X1;x++){float px=x+.5f,py=y+.5f;
   float w1=((px-a[0])*(d[1]-a[1])-(py-a[1])*(d[0]-a[0]))*ia,w2=((b[0]-a[0])*(py-a[1])-(b[1]-a[1])*(px-a[0]))*ia,w0=1-w1-w2;if(w0<-1e-4f||w1<-1e-4f||w2<-1e-4f)continue;
   float z=w0*a[2]+w1*b[2]+w2*d[2];int k=y*W+x;if(z>=zb[k])continue;zb[k]=z;
   float N[3],C[3];for(int j=0;j<3;j++){N[j]=w0*n[3*q[0]+j]+w1*n[3*q[1]+j]+w2*n[3*q[2]+j];C[j]=w0*c[3*q[0]+j]+w1*c[3*q[1]+j]+w2*c[3*q[2]+j];}
   float l=1/sqrtf(N[0]*N[0]+N[1]*N[1]+N[2]*N[2]+1e-9f);N[0]*=l;N[1]*=l;N[2]*=l; /* N: x dir, y prof(-frente), z cima */
   float A=w0*ao[q[0]]+w1*ao[q[1]]+w2*ao[q[2]];float*O=o+4*k;O[3]=1;
   if(m==2){O[0]=C[0];O[1]=C[1];O[2]=C[2];continue;}
   float nl=N[0]*L[0]+N[1]*L[1]+N[2]*L[2],fr=-N[1];
   float s=.55f*ss(-.10f,.22f,nl)+.45f*ss(-.35f,.95f,nl);s*=.35f+.65f*ss(.0f,.9f,A);
   float rm=ss(.55f,.98f,1-fr)*ss(-.1f,.6f,N[0]*.75f+N[2]*.55f)*(m==1?.25f:.55f);
   float up=.5f+.5f*N[2];
   static const float S0[3]={.60f,.52f,.62f};
   for(int j=0;j<3;j++){float sh=S0[j]+ (j==2?.06f:0.f)*up;float q_=C[j]*(sh+(1.045f-sh)*s);q_+=rm*((j==0?1.f:j==1?.90f:.74f)-q_)*.55f*ss(.1f,.8f,A);O[j]=q_;}
   if(m==1||m==3){float hx=L[0],hy=L[1]-1,hz=L[2],hl=1/sqrtf(hx*hx+hy*hy+hz*hz);float nh=(N[0]*hx+N[1]*hy+N[2]*hz)*hl;float sp=m==1?ss(.955f,.985f,nh)*.55f:ss(.80f,.99f,nh)*.16f;for(int j=0;j<3;j++)O[j]+=(1-O[j])*sp;}
  }}}
/* contorno + reducao 2x -> rgba premult uint8 (BGR) */
void fin(const float*zb,const float*o,int W,int H,int r,float zd,const float*ol,unsigned char*out){
 int w=W/2,h=H/2;unsigned char*e=calloc((size_t)W*H,1);float*hd=malloc(sizeof(float)*W*H);
 /* linha externa: dilatacao separavel via distancia curta */
 int*dx=malloc(sizeof(int)*W*H);for(int y=0;y<H;y++){int d=999;for(int x=0;x<W;x++){d=o[4*(y*W+x)+3]>0?0:d+1;dx[y*W+x]=d;}d=999;for(int x=W-1;x>=0;x--){d=o[4*(y*W+x)+3]>0?0:d+1;if(d<dx[y*W+x])dx[y*W+x]=d;}}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int k=y*W+x;if(o[4*k+3]>0){ /* linhas internas por salto de profundidade */
   float z=zb[k];float m=0;for(int i=-2;i<=2;i+=2)for(int j=-2;j<=2;j+=2){int X=x+j,Y=y+i;if(X<0||Y<0||X>=W||Y>=H)continue;int q=Y*W+X;if(o[4*q+3]>0){float g=z-zb[q];if(g>m)m=g;}}
   hd[k]=ss(zd,zd*2.2f,m);e[k]=1;}
  else{hd[k]=0;int b=0;for(int i=-r;i<=r&&!b;i++){int Y=y+i;if(Y<0||Y>=H)continue;int q=dx[Y*W+x];if(q*q+i*i<=r*r)b=1;}e[k]=b?2:0;}}
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){float R=0,G=0,B=0,A=0;for(int i=0;i<2;i++)for(int j=0;j<2;j++){int k=(2*y+i)*W+2*x+j;if(e[k]==1){float a=hd[k]*.72f;R+=o[4*k]*(1-a)+ol[0]*a;G+=o[4*k+1]*(1-a)+ol[1]*a;B+=o[4*k+2]*(1-a)+ol[2]*a;A+=1;}else if(e[k]==2){R+=ol[0];G+=ol[1];B+=ol[2];A+=1;}}
  unsigned char*q=out+4*(y*w+x);q[0]=(unsigned char)(cl(B/4)*255);q[1]=(unsigned char)(cl(G/4)*255);q[2]=(unsigned char)(cl(R/4)*255);q[3]=(unsigned char)(A/4*255);}
 free(e);free(hd);free(dx);}
void nrm(const float*v,int nv,const int*t,int nt,float*n){memset(n,0,sizeof(float)*3*nv);for(int i=0;i<nt;i++){const int*q=t+3*i;const float*a=v+3*q[0],*b=v+3*q[1],*c=v+3*q[2];float u[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]},w[3]={c[0]-a[0],c[1]-a[1],c[2]-a[2]};float x=u[1]*w[2]-u[2]*w[1],y=u[2]*w[0]-u[0]*w[2],z=u[0]*w[1]-u[1]*w[0];for(int j=0;j<3;j++){float*p=n+3*q[j];p[0]+=x;p[1]+=y;p[2]+=z;}}}
