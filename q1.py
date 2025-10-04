class Queue:
    def __init__(self,size):
        self. queue=[None]* size
        self.front=0 #points to the first element
        self.rear=0  #points to the index where the next element will go
        self.size= size
        self.available= size# free slots left
    def enqueue(self,i):
        if self.available==0:
            print("queue overflow")
        else:
            self.queue[self.rear]=i
            self.rear=(self.rear+1)% self.size#circular queue
            self.available-=1
    def dequeue(self):
        if self.available==self.size:
            print("queue underflow")
        else:
            self.queue[self.front]=None
            self.front=(self.front+1)%self.size
            self.available+=1
    def  peek(self):
        print(self.queue[self.front])#shows the element at the front of the queue
    def get_rear(self):
        print(self.queue[self.rear])#shows the element at the current rear position
    def print_que(self):
        print(self.queue)

queue1=Queue(4)
queue1.print_que()
queue1.enqueue(125)
queue1.print_que()
queue1.dequeue()
queue1.print_que()