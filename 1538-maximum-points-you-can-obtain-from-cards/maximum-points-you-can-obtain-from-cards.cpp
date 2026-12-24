class Solution {
public:
    int maxScore(vector<int>& cardPoints, int k) {
        int s=0,m=0,c=0,n=cardPoints.size();
        for(int i : cardPoints){
            s=s+i;
        }
        for(int i=0;i<n-k;i++){
            c=c+cardPoints[i];
        }
        m=c;
        int l=0;
        for(int r=n-k;r<cardPoints.size();r++){
            c=c+cardPoints[r]-cardPoints[l];
            l++;
            if(c<m){
                m=c;
            }
        }
        return s-m;
        
    }
};