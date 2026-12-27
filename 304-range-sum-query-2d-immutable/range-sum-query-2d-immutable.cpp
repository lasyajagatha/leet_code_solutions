class NumMatrix {
public:
    vector<vector<int>> a;
    int i,j,s;
    NumMatrix(vector<vector<int>>& nums) {
        for(i=0;i<nums.size();i++){
            s=0;
            vector<int> b;
            for(j=0;j<nums[0].size();j++){
                s=s+nums[i][j];
                b.push_back(s);
            }
            a.push_back(b);
        }
        
    }
    
    int sumRegion(int row1, int col1, int row2, int col2) {
        int m=0;
        i=col1,j=row1;
        
        if (col1==0){
            cout<<a[0].size()<<" "<<j<<"\n";
            while(j<=row2 && col2<a[0].size()){
                m=m+a[j][col2];
                j++;
            }
        }else{
            cout<<a[0].size()<<" "<<j;
            while(j<=row2 && col2<a[0].size()){
                m=m+(a[j][col2]-a[j][col1-1]);
                j++;
            }
        
        }
        return m;
    }
};

/**
 * Your NumMatrix object will be instantiated and called as such:
 * NumMatrix* obj = new NumMatrix(matrix);
 * int param_1 = obj->sumRegion(row1,col1,row2,col2);
 */