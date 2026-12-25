bool checkGoodInteger(int n) {
    int a=0;
    int a1=0;
    int digit=0;
    while (n>0){
        digit=n%10;
        a+=pow(digit,2);
        a1+=digit;
        n=n/10;
    }
    return (a-a1>=50);
}