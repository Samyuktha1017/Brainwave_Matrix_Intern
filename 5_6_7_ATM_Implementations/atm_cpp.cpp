
#include <iostream>
using namespace std;
int main(){
    double balance=1000.0;
    while(true){
        cout<<"\n1.Check 2.Deposit 3.Withdraw 4.Exit\n";
        int c; cin>>c;
        if(c==1) cout<<"Balance: "<<balance<<endl;
        else if(c==2){ double d; cin>>d; balance+=d; }
        else if(c==3){ double w; cin>>w; if(w>balance) cout<<"Insufficient\n"; else balance-=w; }
        else break;
    }
    return 0;
}
