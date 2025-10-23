def retrieve_docs(question, collections_dict, k=5):
    all_docs = []
    for name, chroma in collections_dict.items():
        retriever = chroma.as_retriever(search_type="similarity", search_kwargs={"k": k})
        docs = retriever.get_relevant_documents(question)
        all_docs.extend(docs)
    # Dedup by content
    seen = set()
    unique_docs = []
    for doc in all_docs:
        content = doc.page_content
        if content not in seen:
            seen.add(content)
            unique_docs.append(doc)
    return unique_docs