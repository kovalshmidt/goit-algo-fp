class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Precvious node does not exist.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next
        cur = None

    def search_element(self, data: int) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" ")
            current = current.next
        print()

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def insertion_sort(self):
        srt_head = None
        current = self.head

        while current:
            next_node = current.next

            if srt_head is None or srt_head.data >= current.data:
                current.next = srt_head
                srt_head = current
            else:
                srtd_current = srt_head
                while srtd_current.next and srtd_current.next.data < current.data:
                    srtd_current = srtd_current.next

                current.next = srtd_current.next
                srtd_current.next = current

            current = next_node

        self.head = srt_head


def merge_sorted_lists(l1, l2):
    dummy = Node()
    tail = dummy

    head1 = l1.head
    head2 = l2.head

    while head1 and head2:
        if head1.data <= head2.data:
            tail.next = head1
            head1 = head1.next
        else:
            tail.next = head2
            head2 = head2.next
        tail = tail.next

    tail.next = head1 if head1 else head2

    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list


# Test
llist = LinkedList()
llist.insert_at_end(3)
llist.insert_at_end(1)
llist.insert_at_end(4)
llist.insert_at_end(2)
llist.insert_at_end(7)
llist.insert_at_end(8)
llist.insert_at_end(6)
llist.insert_at_end(5)

print("Original:")
llist.print_list()

llist.insertion_sort()
print("Sorted:")
llist.print_list()

llist.reverse()
print("Reversed:")
llist.print_list()

l1 = LinkedList()
l1.insert_at_end(1)
l1.insert_at_end(3)
l1.insert_at_end(5)

l2 = LinkedList()
l2.insert_at_end(2)
l2.insert_at_end(4)
l2.insert_at_end(6)

print("List 1:")
l1.print_list()

print("List 2:")
l2.print_list()

merged = merge_sorted_lists(l1, l2)
print("Merged:")
merged.print_list()
