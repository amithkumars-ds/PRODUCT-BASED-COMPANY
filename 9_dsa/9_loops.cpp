// print numbers 1 to 5

#include <iostream>
using namespace std;

int main(){
    for(int i=1; i<=5; i++){
        cout << i << " ";
    }

    cout << "\n";

    int i=1;
    while(i<=5){
        cout << i << " ";
        i++;
    }

    cout << endl;

    cout << "Sum of numbers" << endl;
    int n, sum=0;
    cout << "Enter n: ";
    cin >> n;

    for(int i=1; i<=n; i++){
        sum += i;
    }

    // sum of odd numbers
    int odd_sum =0;
    for(int i=0; i<=n; i++){
        if(i%2!=0){
            odd_sum += i;
        }
    }

    cout << "Sum: " << sum << endl;
    cout << "Odd sum: " << odd_sum << endl;


    // sum of odd numbers with while
    int sum2 = 0;
    int j=1;
    while(j<10){
        if(j%2!=0){
            sum2 += j;
        }
        j++;
    }
    cout << "Odd sum: " << sum2 << endl;

    // even sum
    int evenSum = 0;
    for(int k=0; k<=10; k++){
        if(k%2==0){
            evenSum += k;
        }
    }

    cout << "Even sum: " << evenSum << endl;

    // do-while loop
    int l = 5;
    do{
        cout << "Hello kumar!";
        l--;
    }while(l>0);

    return 0;
}
