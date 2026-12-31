class TextEditor:

    def __init__(self):
        self.left=[]
        self.right=[]


    def addText(self, text: str) -> None:
        for e in text:
            self.left.append(e)

    def deleteText(self, k: int) -> int:
        deleted_chr=min(k,len(self.left))
        self.left=self.left[:len(self.left)-deleted_chr]
        return deleted_chr

    def cursorLeft(self, k: int) -> str:
        k=min(len(self.left),k)
        while k:
            self.right.append(self.left.pop())
            k-=1
        return ''.join(self.left[len(self.left)-min(10,len(self.left)):])


    def cursorRight(self, k: int) -> str:
        k=min(len(self.right),k)
        while k:
            self.left.append(self.right.pop())
            k-=1
        return ''.join(self.left[len(self.left)-min(10,len(self.left)):])
    def __str__(self):
        return ''.join(self.left)+''.join(self.right[::-1])