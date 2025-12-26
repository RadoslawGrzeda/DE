class Solution(object):
    def addTwoNumbers(self, l1, l2):
        head=ListNode(0)
        node=head
        digit1=''
        digit2=''
        currentNode=l1
        while currentNode:
            digit1+=str(currentNode.val)
            currentNode=currentNode.next

        currentNode2=l2
        while currentNode2:
            digit2+=str(currentNode2.val)
            currentNode2=currentNode2.next
        
        sum=int(digit1[::-1])+int(digit2[::-1])

        for i in str(sum)[::-1]:
            node.next=ListNode(int(i))
            node=node.next
        return head.next

''''
l1 = [2,4,3]
l2 = [5,6,4]

class node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

node3=node(3)
node4=node(4,node3)
node2=node(2,node4)

node4=node(4)
node6=node(6,node4)
node5=node(5,node6)

currentNode=node2
digit1=''
digit2=''
while currentNode:
    digit1+=str(currentNode.val)
    currentNode=currentNode.next

currentNode2=node5
while currentNode2:
    digit2+=str(currentNode2.val)
    currentNode2=currentNode2.next
'''
'''
        # nb1='' 
        # nb2=''
        # nb1+=''.join(str(i) for i in l1[::-1])
        # nb2+=''.join(str(i) for i in l2[::-1])
        # numer=int(nb1)+int(nb2)
        # num=[int(i) for i in str(numer)[::-1]]
        # return num
        iter1=0
        val1=''
        iter2=0
        val2=''
        while iter1<len(l1):
            val1+=str(l1[iter1])
            iter1+=1
        
        while iter2<len(l2):
            val2+=str(l2[iter2])
            iter2+=1    
        sum=int(val1[::-1])+int(val2[::-1])
        return [int(i) for i in str(sum)[::-1]]
'''