  class Node {
    int key, val;
    Node prev, next;

    public Node(int key, int val) {
      this.key = key;
      this.val = val;

    }
  }

  class LRUCache {
    int sz;
    Node head;
    Node tail;
    Map<Integer, Node> map;

    public LRUCache(int capacity) {
      this.sz = capacity;
      this.head = new Node(-1, -1);
      this.tail = new Node(-1, -1);
      this.head.next = this.tail;
      this.tail.prev = this.head;
      this.map = new HashMap<>();

    }

    public int get(int key) {
      if (!this.map.containsKey(key))
        return -1;
      var node = this.map.get(key);
      this.put(node.key, node.val);
      return node.val;
    }

    public void put(int key, int value) {
      var node = this.map.getOrDefault(key, new Node(key, value));
      node.val = value;
      this.delete(node);
      node.next = this.head.next;
      node.prev = this.head;
      this.head.next.prev = node;
      this.head.next = node;
      this.sz -= 1;
      this.map.put(key,node);
      if (this.sz < 0)
        this.delete(this.tail.prev);
    }

    private void delete(Node node) {
      if (!this.map.containsKey(node.key))
        return;
      node.prev.next = node.next;
      node.next.prev = node.prev;
      this.map.remove(node.key);
      this.sz++;
    }
  }