class RagService: # module, called "service" to signify role in target architecture
    def __init__(self, store, k=3): # relevant results to retrieve (top 3)
        self._store, self._k = store, k

    def retrieve(self, query):
        return self._store.search(query, self._k) # uses the vector store to search the knowledge base