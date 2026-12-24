#include<map>
class Solution {
public:
    int numberOfSubstrings(string s) {
        map<char,int> m;
        m.insert({'a',0});
        m.insert({'b',0});
        m.insert({'c',0});
        int l=0,r=0,c=0,n=s.size();
        for(r=0;r<s.size();r++){
            m[s[r]]++;
           while (m['a']>0 && m['b']>0 && m['c']>0){
                c=c+1+(n-r-1);
                m[s[l]]--;
                l++;
           } 
        }
        return c;
        
    }
};