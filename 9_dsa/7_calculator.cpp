#include <iostream>
using namespace std;

int main(){
    int a, b;

    cout << "Enter a:";
    cin >> a;

    cout << "Enter b:";
    cin >> b;

    // perform math ops
    int sum = a+b;
    int difference = a-b;
    int product = a*b;
    int dividend = a/b;
    int remainder = a%b;

    // displaying results
    cout << "\nResults" << endl;
    cout << "Sum: " << sum << endl;
    cout << "Difference: " << difference << endl;
    cout << "Product: " << product << endl;
    cout << "Dividend: " << dividend << endl;
    cout << "Remainder: " << remainder << endl;

    return 0;
}
