/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode *prev=NULL,*curr,*temp;
        curr=head;
        while(curr!=NULL){
            if(prev!=NULL && prev->val==curr->val){
                curr->val=1000;
                curr=curr->next;
            
            if (curr!=NULL && prev->val!=curr->val){
                prev->val=1000;
                prev=curr;
                curr=curr->next;
            }else if (curr==NULL){
                prev->val=1000;
            }
            } else{
                prev=curr;
                curr=curr->next;
            }

        }
        curr=head,prev=NULL;
        while(curr!=NULL){
            if(curr->val==1000){
                if(curr==head){
                    head=head->next;
                    curr=head;
                }else{
                    prev->next=curr->next;
                    temp=curr;
                    curr=curr->next;
                    delete temp;
                }
            } else{
                prev=curr;
                curr=curr->next;
            }
        }
        return head;
        
    }
};