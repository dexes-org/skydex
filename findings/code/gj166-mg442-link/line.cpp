#include <zlib.h>
#include <iostream>
#include <cstring>
#include <vector>
#include <algorithm>
#include <string>
#include <cmath>
#include <iomanip>
#include <fstream>
using namespace std;
struct Obs{ int row;char key[8],site[4],band;double mjd,ra,dec;float mag;};
double readval(const char* p,int n){char b[30];memcpy(b,p,n);b[n]=0;char* tail;double x=strtod(b,&tail);if(tail==b)return NAN;return x;}
int day(int year,int month){
 int a=(14-month)/12,y=year+4800-a,m=month+12*a-3;
 return (153*m+2)/5+365*y+y/4-y/100+y/400-32045-2400001;
}
string trim(const char *k){string t=k;auto i=t.find_first_not_of(' ');if(i==string::npos)return "";return t.substr(i,t.find_last_not_of(' ')-i+1);}
string quote(string s){string q="\"";for(auto c:s){q+=c;if(c=='"')q+=c;}q+='"';return q;}
int main(int argc,char**argv){
 int lo=atoi(argv[1]),hi=atoi(argv[2]),n=atoi(argv[3]);
 vector<double> index(long(hi-lo+1)*n*3);
 FILE* fin=fopen("duo/itfindex.bin","rb");
 if(!fin||fread(index.data(),sizeof(double),index.size(),fin)!=index.size())return 1;
 fclose(fin);
 gzFile f=gzopen("sweep/itf.gz","rb");if(!f){cerr<<"Missing sweep/itf.gz"<<endl;return 2;}
 char b[512];
 long row=0,phot=0,numer=0,matched=0;
 ofstream out("work/itf/rawitf.csv"),lines("work/itf/readitf.txt");
 out<<setprecision(15);
 out<<"curve,line,site,id,mjd,ra,dec,mag,band,flag,asec\n";
 while(gzgets(f,b,512)){
  row++;
  if(strlen(b)<80||b[15]<'1'||b[15]>'2'||(b[44]!='-'&&b[44]!='+')||b[14]=='s'||b[14]=='v'||b[14]=='r'||b[14]=='R')continue;
  int y=readval(b+15,4),m=readval(b+20,2);
  if(y<1929||y>2026||m<1||m>12)continue;
  Obs o{};o.row=row;
  memcpy(o.site,b+77,3);memcpy(o.key,b+5,7);o.band=b[70];if(memcmp(o.key,"       ",7)==0)continue;
  o.mjd=day(y,m)+readval(b+23,9);
  o.ra=15*(readval(b+32,2)+readval(b+35,2)/60+readval(b+38,6)/3600);
  o.dec=(b[44]=='-'?-1:1)*(readval(b+45,2)+readval(b+48,2)/60+readval(b+51,5)/3600);
  o.mag=readval(b+65,5);
  if(!(o.mjd>0&&o.ra>=0&&o.ra<=360&&abs(o.dec)<=90))continue;
  if(!(o.mjd>=lo&&o.mjd<hi))continue;
  phot++;
  double ra=o.ra*(M_PI/180),de=o.dec*(M_PI/180);
  double X=cos(ra)*cos(de),Y=sin(ra)*cos(de),Z=sin(de);
  int k=int(o.mjd)-lo;double b1=o.mjd-int(o.mjd),b0=1-b1;
  const double *p=&index[k*n*3];
  bool any=false;
  for(int i=0;i<n;i++,p+=3){
   double dx=p[0]*b0+p[n*3]*b1-X;
   if(abs(dx)>.010)continue;
   double dy=p[1]*b0+p[n*3+1]*b1-Y;
   if(abs(dy)>.010)continue;
   double dz=p[2]*b0+p[n*3+2]*b1-Z;
   double e=sqrt(dx*dx+dy*dy+dz*dz)*206264.806247;
   if(e>1540.)continue;
   any=true;
   matched++;
   out<<i<<","<<row<<","<<quote(trim(o.site))<<","<<quote(trim(o.key))<<","<<o.mjd<<","<<o.ra<<","<<o.dec<<","<<o.mag<<","<<quote(string(1,b[70]))<<","<<quote(string(1,b[14]))<<","<<e<<"\n";
  }
  if(any){lines<<row<<" "<<b;numer++;}
 }
 cerr<<row<<" lines, "<<phot<<" in range, "<<numer<<" selected, "<<matched<<" line/ephemeris pairs"<<endl;
}
