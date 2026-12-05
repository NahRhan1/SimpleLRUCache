from collections import OrderedDict

class QueryLRUCache:
    def __init__(self, kapasitas: int = 3):
        self.kapasitas = kapasitas
        self.cache = OrderedDict()

    def ambil(self, query: str) -> str | None:
        kunci = query.strip().lower()
        if kunci not in self.cache:
            return None
        self.cache.move_to_end(kunci)s
        return self.cache[kunci]

    def simpan(self, query: str, jawaban: str):
        kunci = query.strip().lower()
        if kunci in self.cache:
            self.cache.move_to_end(kunci)
        self.cache[kunci] = jawaban
        if len(self.cache) > self.kapasitas:
            self.cache.popitem(last=False)

if __name__ == "__main__":
    memori = QueryLRUCache(kapasitas=2)
    memori.simpan("Apa itu AI?", "AI adalah kecerdasan buatan.")
    memori.simpan("Apa itu RAG?", "RAG menggabungkan pencarian dan LLM.")

    print("Cek 1:", memori.ambil("apa itu ai?"))
    memori.simpan("Apa itu FastAPI?", "Framework web Python modern.")
    print("Cek RAG (terhapus otomatis):", memori.ambil("apa itu rag?"))
    print("Isi Cache Sekarang:", list(memori.cache.keys()))