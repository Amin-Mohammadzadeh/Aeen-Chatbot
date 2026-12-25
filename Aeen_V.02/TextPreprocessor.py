from hazm import Normalizer, WordTokenizer
import re
from typing import List

class TextPreprocessor:
    def __init__(self):
        self.normalizer = Normalizer()
        self.tokenizer = WordTokenizer()

    def preprocess(self, text: str, remove_punc: bool = True) -> str:
        if text is None:
            return ""
        text = self.normalizer.normalize(text)
        text = ' '.join(text.split())   
        if remove_punc:
            text = re.sub(r'[^\w\s]', '', text, flags=re.UNICODE)
        return text

    def tokenize(self, text: str) -> List[str]:
        if text is None:
            return []
        return self.tokenizer.tokenize(text)

    def chunk_text(self, text: str, max_words: int = 200, overlap: int = 50) -> List[str]:
        if text is None or text == "":
            return []

        if max_words <= overlap:
            raise ValueError("overlap must be bigger that max_words")

        cleaned = self.preprocess(text, remove_punc=True)
        words = self.tokenize(cleaned)

        chunks: List[str] = []
        start = 0
        n = len(words)
        step = max_words - overlap

        while start < n:
            end = min(start + max_words, n)
            chunk = " ".join(words[start:end])
            chunks.append(chunk)
            start += step

        return chunks