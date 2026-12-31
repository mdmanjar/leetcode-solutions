class TextEditor:

    def __init__(self):
        self.left = []
        self.right = []

    def addText(self, text: str) -> None:
        self.left.extend(text)

    def deleteText(self, k: int) -> int:
        deleted_chr = min(k, len(self.left))
        if deleted_chr:
            del self.left[-deleted_chr:]
        return deleted_chr

    def cursorLeft(self, k: int) -> str:
        k = min(len(self.left), k)
        if k:
            # Push reversed so the nearest char to the cursor is at the end of self.right
            self.right.extend(self.left[-k:][::-1])
            del self.left[-k:]
        return ''.join(self.left[-10:])

    def cursorRight(self, k: int) -> str:
        k = min(len(self.right), k)
        if k:
            self.left.extend(self.right[-k:][::-1])
            del self.right[-k:]
        return ''.join(self.left[-10:])