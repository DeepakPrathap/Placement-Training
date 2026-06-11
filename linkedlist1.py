class Node:
	def __init__(self,data):
		self.data=data
		self.next=None
class LinkedList:
	def __init__(self):
		self.head=None
	def append(self,data):
		new_node=Node(data)
		if self.head is None:
			self.head=new_node
			return
		temp=self.head
		while temp.next!=None:
			temp=temp.next
		temp.next=new_node
	def display(self):
		temp=self.head
		while temp:
			print(temp.data,end="->")
			temp=temp.next
		print(None)
	def couunt(self):
		c=0
		temp=self.head
		while temp:
			c+=1
			temp=temp.next
		print(c)	
	def evenc(self):
		ec=0
		temp=self.head
		while temp:
			if temp.data%2==0:
				ec+=1
			temp=temp.next
		print(ec)
	def primec(self):
		pr=0
		temp=self.head
		while temp:
			for i in range(2, int(temp.data**0.5) + 1):
				if(temp.data%2==0):
					break
				else:
					pr+=1
			temp=temp.next		
		print(pr)			
				
l1=LinkedList()
l1.append(1)
l1.append(2)
l1.append(3)
l1.append(4)
l1.display()
l1.couunt()
l1.evenc()
l1.primec()