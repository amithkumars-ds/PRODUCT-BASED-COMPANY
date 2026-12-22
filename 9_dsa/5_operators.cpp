#include <iostream>
using namespace std;

int main(){
    int a=9, b=5;

    cout << "Sum: " << (a+b) << endl;
    cout << "Difference: " << (a-b) << endl;
    cout << "Product: " << (a*b) << endl;
    cout << "Division: " << (a/b) << endl;
    cout << "Modulo: " << (a%b) << endl;

    cout << (a==b) << endl;
    cout << (a!=b) << endl;
    cout << (a<b) << endl;
    cout << (a<=b) << endl;
    cout << (a>b) << endl;
    cout << (a>=b) << endl;

    cout << ((3 < 1) || (3 > 2)) << endl;
    cout << ((3 < 1) && (3 > 2)) << endl;

    return 0;
}
