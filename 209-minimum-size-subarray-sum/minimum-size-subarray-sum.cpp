class Solution {
public:
    int minSubArrayLen(int target, vector<int>& nums) {
        int sum=nums[0],len=nums.size(),l=0,r=0,a=0;
        while(l<=r && r<nums.size()){
            if(sum>=target){
                a=1;
                if(r-l+1 < len){
                    len=r-l+1;
                }
                sum=sum-nums[l];
                l=l+1;
            }else{
                r=r+1;
                if(r<nums.size())
                    sum=sum+nums[r];
            }
        }
        if(a==0)
            len=0;
        return len;
    }
};