import java.util.HashMap;
class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        HashMap<Integer,Integer> h=new HashMap<>();
        int l=0;
        for(int i : nums){
            h.put(i,l);
            l=l+1;
        }
        int i,j,r;
        for(i=0;i<operations.length;i++){
            r=h.get(operations[i][0]);
            h.remove(operations[i][0]);
            h.put(operations[i][1],r);
        }
        for(int m : h.keySet()){
            i=h.get(m);
            nums[i]=m;
            i++;
        }
        return nums;
    }
}