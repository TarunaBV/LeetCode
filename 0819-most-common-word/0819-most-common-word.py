from collections import Counter
class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        paragraph = paragraph.lower()
        paragraph = paragraph.replace(',',' ')
        paragraph = paragraph.replace('.',' ')
        paragraph = paragraph.replace('!',' ')
        paragraph = paragraph.replace('?',' ')
        paragraph = paragraph.replace('\'',' ')
        paragraph = paragraph.replace(';',' ')
        words = paragraph.split()
        count = Counter(words)
        count_sor = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
        for k in count_sor.keys():
            if k not in banned:
                return k