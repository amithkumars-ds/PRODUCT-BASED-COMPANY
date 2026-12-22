#include <iostream>
using namespace std;

int main(){
    int score=69;

    if(score >= 85){
        cout << "Distinction" << endl;
    }else if(score >= 70 && score < 85){
        cout << "First Class" << endl;
    }else if(score >=60 && score < 70){
        cout << "Second class" << endl;
    }else{
        cout << "Fail" << endl;
    }

    char ch;
    cout << "Enter character: ";
    cin >> ch;

    if(ch >= 'a' && ch <= 'z'){
        cout << "lowercase\n";
    }else{
        cout << "uppercase\n";
    }

    int n = -45;
    cout << (n>=0 ? "positive":"negative") << endl;

    return 0;
}
