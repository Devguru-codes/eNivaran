fn = r"c:\Users\devgu\Downloads\eNivaran_SIH25-main-all-fixed\eNivaran_SIH25-main\templates\my_complaints.html"
with open(fn, 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i in range(175, 185):
    print(i+1, repr(lines[i]))
