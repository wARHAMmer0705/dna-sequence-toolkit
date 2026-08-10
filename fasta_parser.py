class Node:
    def __init__(self, name, sequence):
        self.name = name
        self.sequence = sequence
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, name, sequence):
            if self.head == None:
                self.head = Node(name, sequence)
                return
    
            current = self.head
    
            
            while current.next:
                current = current.next
            current.next = Node(name, sequence)
    
    def print_all(self):
        current = self.head
        while current:
            print("name: ", current.name, "sequence: ", current.sequence)
            current = current.next
    
    def find(self, name):
        current = self.head
            
        while current:
            if current.name == name:
                return current
            current = current.next
        return None
    
    def traverse(self):
        current = self.head
        while current:
            yield current.name, current.sequence
            current = current.next

def parser(fasta_directory):

    LL = LinkedList()

    print("skibidi")
    with open(fasta_directory, "r") as file:
        name = "head node"
        sequence = ""
        for line in file:
            
            x = line
            if x.startswith(">"):
                
                LL.append(name, sequence)
                name = x.strip()[1:]
                sequence = ""
                continue

            if x is None:
                continue

            sequence += x.strip()

        LL.append(name, sequence)
        LL.head = LL.head.next
            

        
                    
    return LL

