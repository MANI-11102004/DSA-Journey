class Node{
    int data;
    Node next;
    Node(int data){
        this.data = data;
        this.next = null;
    }
}
class LinkedList1{
    public static void main(String args[]){
        Node node1 = new Node(10);
        Node node2 = new Node(20);
        Node node3 = new Node(30);
        Node node4 = new Node(40);
        node1.next = node2;
        node2.next = node3;
        node3.next = node4;
        System.out.println("Linked List: ");
        Node current = node1;
        while(current != null){
            System.out.print(current.data + " ");
            current = current.next;
        }
        System.out.println(); // Print a new line at the end
    }
}