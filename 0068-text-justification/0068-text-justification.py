class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        ans = []
        left = 0
        wordLen = 0
        wordCount = 0

        def add_one():
            nonlocal left
            ans.append(words[left] + ' ' * (maxWidth - len(words[left])))
            left += 1

        def add_multi():
            nonlocal left
            gaps = wordCount - 1
            extra = maxWidth - wordLen - gaps
            even_extra, rem = divmod(extra, gaps)
            temp = []
            right = left + wordCount

            while left < right:
                temp.append(words[left])
                left += 1
                if left < right:  # No spaces after the last word in the line
                    spaces = 1 + even_extra + (1 if rem > 0 else 0)
                    temp.append(' ' * spaces)
                    if rem > 0:
                        rem -= 1

            ans.append(''.join(temp))

        for word in words:
            # Check if adding this word (plus 1 space per gap) exceeds maxWidth
            if wordLen + wordCount + len(word) > maxWidth:
                if wordCount == 1:
                    add_one()
                else:
                    add_multi()
                wordLen = 0
                wordCount = 0

            wordLen += len(word)
            wordCount += 1

        # Handle the last line (left-justified, single space between words)
        last_line = ' '.join(words[left:])
        ans.append(last_line + ' ' * (maxWidth - len(last_line)))

        return ans