def find_lines_containing(filename, keyword):
    matches = []
    with open(filename) as f:
        for num, line in enumerate(f, 1):
            if keyword.lower() in line.lower():
                matches.append(num, line.strip())
        return matches
results = find_lines_containing("sample-file.txt", "lorem")
print(f"There are {len(results)} matching lines")
for num, text in results[:3]:
    print(f"{num}, {text}")