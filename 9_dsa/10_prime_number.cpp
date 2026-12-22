#include <iostream>
using namespace std;

int main(){
    int n;
    bool isPrime = true;

    cout << "Enter number:";
    cin >> n;

    for(int i=2; i*i <= n; i++){
        if(n%i == 0){
            isPrime = false;
        }
    }

    if(isPrime){
        cout << "Number is prime";
    }else{
        cout << "Number is composite";
    }

    cout << endl;

    return 0;
}
