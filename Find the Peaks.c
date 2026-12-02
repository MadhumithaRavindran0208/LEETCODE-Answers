int* findPeaks(int* mountain, int mountainSize, int* returnSize) {
    int *r=(int*)malloc(mountainSize*sizeof(int));
    int ind=0;
    for(int i=1;i<mountainSize-1;i++){
        if((mountain[i-1]<mountain[i])&&(mountain[i+1]<mountain[i])){
            r[ind]=i;
            ind++;
        }
    }
    *returnSize=ind;
    return r;
}
int* findPeaks(int* mountain, int mountainSize, int* returnSize) {
    int *r=(int*)malloc(mountainSize*sizeof(int));
    int ind=0;
    for(int i=1;i<mountainSize-1;i++){
        if((mountain[i-1]<mountain[i])&&(mountain[i+1]<mountain[i])){
            r[ind]=i;
            ind++;
        }
    }
    *returnSize=ind;
    return r;
}