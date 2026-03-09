class PlagiarismDetector:

    def __init__(self):
        self.ngram_index = {}

    def get_ngrams(self, text, n=5):

        words = text.split()
        grams = []

        for i in range(len(words)-n+1):
            grams.append(" ".join(words[i:i+n]))

        return grams

    def indexDocument(self, docId, text):

        grams = self.get_ngrams(text)

        for gram in grams:
            if gram not in self.ngram_index:
                self.ngram_index[gram] = set()

            self.ngram_index[gram].add(docId)

    def compare(self, text):

        grams = self.get_ngrams(text)

        matches = {}

        for gram in grams:
            if gram in self.ngram_index:
                for doc in self.ngram_index[gram]:
                    matches[doc] = matches.get(doc,0)+1

        return matches


detector = PlagiarismDetector()

detector.indexDocument("essay1","machine learning is very powerful technology")

print(detector.compare("machine learning is powerful"))