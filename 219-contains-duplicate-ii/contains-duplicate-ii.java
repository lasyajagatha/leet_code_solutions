import java.util.HashMap;
class Solution {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        int l=0,r;
        HashMap<Integer,Integer> h=new HashMap<>();
        for(r=0;r<nums.length;r++){
            if (h.getOrDefault(nums[r],-1)==-1){
                h.put(nums[r],r);
            }else{
                if (Math.abs(r-h.get(nums[r]))<=k){
                    return true;
                } else {
                    h.put(nums[r],r);
                }
            }
        }
        return false;
    }
}