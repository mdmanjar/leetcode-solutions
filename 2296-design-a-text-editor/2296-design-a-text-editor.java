class TextEditor {
  List<Character> left, right;

  public TextEditor() {
    left = new ArrayList<>();
    right = new ArrayList<>();
  }

  public void addText(String text) {
    for (var c : text.toCharArray())
      left.add(c);
  }

  public int deleteText(int k) {
    int n = Math.min(k, left.size());
    while (k > 0 && !left.isEmpty()) {
      left.removeLast();
      k -= 1;
    }
    return n;
  }

  public String cursorLeft(int k) {
    while (k > 0 && !left.isEmpty()) {
      right.add(left.removeLast());
      k -= 1;
    }
    var sb = new StringBuilder();
    var n =Math.min(10, left.size());
    for (int i = 0; i < n; i++)
      sb.append(left.get(left.size()-i-1));
    return sb.reverse().toString();
  }

  public String cursorRight(int k) {
    while (k > 0 && !right.isEmpty()) {
      left.add(right.removeLast());
      k -= 1;
    }
    var sb = new StringBuilder();
    var n = Math.min(10, left.size());
    for (int i = 0; i < n; i++)
      sb.append(left.get(left.size()-i-1));
    return sb.reverse().toString();
  }
}