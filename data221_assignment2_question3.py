def findNearDuplicates(filepath):
    with open(filepath) as file:
        lines = [line.strip() for line in file.readlines()]
    groups = {}

    for num, line in enumerate(lines, 1):
        clean_lines = line.lower().strip(".,!?;:\"'")

        groups.setdefault(clean_lines, []).append((num, line))

    duplicates = [for group in groups.values() if len(group) > 1]

    print(f"There are {len(duplicates)} duplicates")
    for i, group in enumerate(duplicates[:2], 1):
        print(f"Set {i}:")
        for num, text in group:
            print(f"{num}. {text}")
findNearDuplicates("sample-file.txt")