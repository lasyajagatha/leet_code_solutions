class Solution {
public:
    int numSubarrayProductLessThanK(vector<int>& nums, int k) {
        int l=0,r,cnt=0,h=0,m=nums[0];
        long long p=1,q;
        for(int i=1;i<nums.size();i++){
            if(nums[i]<m){
                m=nums[i];
            }
        }
        if (k==0 or m>k){
            return 0;
        }
        for(r=0;r<nums.size();r++){
            p=p*nums[r];
            while(p>=k && l<nums.size()){
                p=p/nums[l];
                l++;
            }
            if (l==nums.size()){
                break;
            }
            cnt+=(r-l+1);
        }
       
        return cnt;
    }
};