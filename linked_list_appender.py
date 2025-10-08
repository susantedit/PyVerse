class Node:
    """
    A single element (node) in a linked list.
    Stores data and a reference (pointer) to the next node.
    """
    def __init__(self, data):
        self.data = data
        self.next = None  # Initially points to nothing

class SinglyLinkedList:
    """
    The main structure managing the linked list.
    """
    def __init__(self):
        self.head = None  # The start of the list is initially empty

    def append_node(self, new_data):
        """
        Inserts a new node at the end of the list.
        
        Args:
            new_data: The data to be stored in the new node.
        """
        # 1. Create the new Node object
        new_node = Node(new_data)
        
        # 2. Check if the list is empty
        if self.head is None:
            self.head = new_node
            return

        # 3. Traverse the list to find the last node
        last = self.head
        while last.next:
            last = last.next
            
        # 4. Point the last node's 'next' pointer to the new node
        last.next = new_node
        
    def display_list(self):
        """Prints all elements of the list sequentially."""
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        
        print(" -> ".join(elements))

# --- Example Usage ---

if __name__ == "__main__":
    
    my_list = SinglyLinkedList()

    print("Building Linked List...")
    
    # Append the first node (becomes the head)
    my_list.append_node(10)
    print("List after adding 10:")
    my_list.display_list() 
    
    # Append the second node
    my_list.append_node(20)
    print("List after adding 20:")
    my_list.display_list()
    
    # Append the third node
    my_list.append_node(30)
    print("List after adding 30:")
    my_list.display_list()
    
    # The final output should be: 10 -> 20 -> 30
