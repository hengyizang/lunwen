// Audit Saleae transition exports with a bounded-memory streaming parser.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
// On Windows use the MinGW-w64 or equivalent GNU toolchain.
#ifdef _WIN32
static std::time_t utc_seconds(std::tm* t) { return _mkgmtime(t); }
#else
static std::time_t utc_seconds(std::tm* t) { return timegm(t); }
#endif
using ns = long long;
using Histogram = std::map<ns,ns>;
double median(const Histogram& h) {
    ns n=0, cum=0, a=-1, b=-1;
    for(auto p:h) n+=p.second;
    for(auto p:h){cum+=p.second; if(a<0 && cum>(n-1)/2) a=p.first; if(cum>n/2){b=p.first; break;}}
    return (a+b)/2000.; // microseconds
}
int digits(const char* p,int n){
    int x=0; while(n--){if(*p<'0'||*p>'9') return -1; x=x*10+*p++-'0';} return x;
}
int main(int argc,char**argv){
    if(argc!=4) return 2;
    std::ifstream in(argv[1],std::ios::binary);
    const ns lo=std::atoll(argv[2]), hi=std::atoll(argv[3]);
    std::string line;
    if(!std::getline(in,line)) return 3;
    if(line.compare(0,3,"\xef\xbb\xbf")==0) line.erase(0,3);
    line.erase(std::remove(line.begin(),line.end(),'"'),line.end());
    if(line.size() && line.back()=='\r') line.pop_back();
    if(line!="Time [s],Hall Sensor A,Hall Sensor B,Hall Sensor C,INHA,INHB,INHC,P7.4 MSP_SYNCH_PWM,nFault") return 4;
    ns rows=0,bad=0,back=0,first=0,t=0,tprev=0,sec=0,rise=0,hall=0,gate=0,low=0,window=0;
    int prev=-1, channel_changes=0, any_high=0, all_high=255, full_changes=0; char prefix[20]={}; Histogram periods,widths;
    while(std::getline(in,line)){
        if(line.size() && line.back()=='\r') line.pop_back();
        bool quoted=!line.empty() && line[0]=='"';
        if(line.size()!=(quoted?69u:51u)){++bad;continue;}
        const char* p=line.data()+quoted;
        if(std::memcmp(p+29,"+00:00",6)!=0 || p[4]!='-' || p[7]!='-' || p[10]!='T' || p[13]!=':' || p[16]!=':' || p[19]!='.'){++bad;continue;}
        if(std::memcmp(prefix,p,19)!=0){
            std::tm x{}; x.tm_year=digits(p,4)-1900;x.tm_mon=digits(p+5,2)-1;x.tm_mday=digits(p+8,2);
            x.tm_hour=digits(p+11,2);x.tm_min=digits(p+14,2);x.tm_sec=digits(p+17,2);
            const int day=x.tm_mday;
            if(x.tm_year<100 || x.tm_mon<0 || x.tm_mon>11 || day<1 || day>31 || x.tm_hour<0 || x.tm_hour>23 || x.tm_min<0 || x.tm_min>59 || x.tm_sec<0 || x.tm_sec>59){++bad;continue;}
            sec=static_cast<ns>(utc_seconds(&x))*1000000000LL;
            if(x.tm_mday!=day){++bad;continue;}
            std::memcpy(prefix,p,19);
        }
        int frac=digits(p+20,9); if(frac<0){++bad;continue;}
        int bits=0; bool valid=true;
        for(int i=0;i<8;i++){
            int k=(quoted?39:36)+i*(quoted?4:2); char v=line[k];
            if(quoted ? (line[k-3]!='"' || line[k-2]!=',' || line[k-1]!='"' || line[k+1]!='"') : line[k-1]!=',') valid=false;
            if(v!='0' && v!='1') valid=false; else bits|=(v-'0')<<i;
        }
        if(!valid){++bad;continue;}
        t=sec+frac;
        if(!rows) first=t;
        if(rows && t<tprev) ++back;
        if(prev>=0) full_changes|=prev^bits;
        if(prev>=0 && !(prev&128) && t>lo && tprev<hi) ++low;
        if(t>=lo&&t<=hi){
            any_high|=bits; all_high&=bits;
            window++; if(!(bits&128))++low;
            if(prev>=0){
                unsigned delta=bits^prev; channel_changes|=delta; hall+=__builtin_popcount(delta&7);gate+=__builtin_popcount(delta&56);
                if(delta&64){
                    if(bits&64){if(rise)++periods[t-rise];rise=t;}
                    else if(rise)++widths[t-rise];
                }
            }
        }
        ++rows;prev=bits;tprev=t;
    }
    if(in.bad())return 5;
    std::cout<<rows<<' '<<bad<<' '<<back<<' '<<first<<' '<<t<<' '<<window<<' '<<hall<<' '<<gate<<' '<<low<<' '<<median(periods)<<' '<<median(widths)<<' '<<channel_changes<<' '<<any_high<<' '<<all_high<<' '<<full_changes<<'\n';
}
