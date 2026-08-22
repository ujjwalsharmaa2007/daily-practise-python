# --- Day 4 ---

# Contact Book
book = {}

def add_contact(book, name, phone, city):
    book[name] = {"phone": phone, "city": city}

def search_contact(book, name):
    if name in book:
        print(book[name])
    else:
        print("Not found")

add_contact(book, "Rahul", "9876543210", "Surat")
search_contact(book, "Rahul")
search_contact(book, "Aman")


# Word Counter
sentence = "the cat sat on the mat the cat ran"
words = sentence.split()
count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print(count)
