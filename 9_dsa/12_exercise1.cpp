#include <iostream>
using namespace std;

int main(){
    // sum of all numbers from 1 to N which are divisible by 3
    int threeSum = 0;
    int n;

    cout << "Enter n: ";
    cin >> n;

    for(int i=1; i<=n; i++){
        if(i%3==0){
            threeSum += i;
        }
    }

    cout << "Sum of numbers divisible by 3: " << threeSum << endl;

    // factorial of a number
    int prod = 1;
    for(int i=1; i<=n; i++){
        prod *= i;
    }

    cout << "Factorial of " << n << " is " << prod << endl;

    return 0;
}
