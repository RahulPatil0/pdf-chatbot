from llama_index.core import SimpleDirectoryReader

documents = SimpleDirectoryReader("data").load_data()

print("📄 Document loaded successfully!")
print("Type 'exit' to quit.\n")

text = documents[0].text.lower()

while True:
    question = input("Ask a question: ")
    if question.lower() == "exit":
        break

    keywords = question.lower().split()
    matches = [line for line in text.split("\n") if any(k in line for k in keywords)]

    if matches:
        print("\nAnswer:")
        print("\n".join(matches[:5]), "\n")
    else:
        print("\nAnswer: Relevant information not found.\n")
