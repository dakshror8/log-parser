import sys

def count_levels(file):
    counts = {}
    for line in file:
        if line == "\n" or line.strip() == "":
            continue
        key = line.split(" ")[0]
        counts[key] = counts.get(key, 0) + 1
    return counts

def main():
    path = sys.argv[1]
    with open(path, "r") as file:
        level_count = count_levels(file)

    print(level_count)


if __name__ == "__main__":
    main()
