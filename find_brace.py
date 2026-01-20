fn = r"c:\Users\devgu\Downloads\eNivaran_SIH25-main-all-fixed\eNivaran_SIH25-main\templates\my_complaints.html"
with open(fn, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if line.strip() == '{':
            print(i, repr(line))
        # also detect lines that are just a single brace maybe with whitespace
        if line.strip() == '{':
            print('LINE', i)
