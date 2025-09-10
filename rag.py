from sentence_transformers import SentenceTransformer
import faiss, os, glob

class RAGStore:
    def __init__(self, model="sentence-transformers/all-MiniLM-L6-v2"):
        self.embedder = SentenceTransformer(model)
        self.index = None
        self.docs = []

    def build(self, folder="data"):
        files = glob.glob(os.path.join(folder, "*.txt"))
        texts = [open(f, encoding="utf-8").read() for f in files]
        self.docs = texts
        embs = self.embedder.encode(texts, convert_to_numpy=True)
        dim = embs.shape[1]
        self.index = faiss.IndexFlatIP(dim)
        faiss.normalize_L2(embs)
        self.index.add(embs)

    def search(self, query, k=2):
        q = self.embedder.encode([query], convert_to_numpy=True)
        faiss.normalize_L2(q)
        D, I = self.index.search(q, k)
        return [self.docs[i] for i in I[0] if i != -1]
