import sys

def count_levels(file):
    counts = {}
    for line in file:
        if line.strip() == "":
            continue
        key = line.strip().split()[0]
        counts[key] = counts.get(key, 0) + 1
    return counts

def main():
    if len(sys.argv) == 1:
        print("usage: logcount\nlogcount: No path provided", file=sys.stderr)
        return 2
    try:
        path = sys.argv[1]
        with open(path, "r") as file:
            level_count = count_levels(file)
    except FileNotFoundError:
        print(f"usage: logcount {sys.argv[1]}\nlogcount: cannot read {sys.argv[1]}: No such file or directory", file=sys.stderr)
        return 1
    except IsADirectoryError:
        print(f"usage: logcount {sys.argv[1]}\nlogcount: cannot read '{sys.argv[1]}': Is a directory: '{sys.argv[1]}'", file=sys.stderr)
        return 1
    except PermissionError:
        print(f"usage: logcount {sys.argv[1]}\nlogcount: cannot read '{sys.argv[1]}': Permission denied", file=sys.stderr)
        return 1
    
    print(level_count)
    return 0
    


if __name__ == "__main__":
    sys.exit(main())
