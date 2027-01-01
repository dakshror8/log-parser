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
        print("usage: logcount <file>\nlogcount: No path provided", file=sys.stderr)
        return 2
    try:
        path = sys.argv[1]
        with open(path, "r") as file:
            level_count = count_levels(file)
    except FileNotFoundError as e:
        print(f"logcount: cannot read {sys.argv[1]}: {e.strerror}", file=sys.stderr)
        return 1
    except IsADirectoryError as e:
        print(f"logcount: cannot read '{sys.argv[1]}': {e.strerror}", file=sys.stderr)
        return 1
    except PermissionError as e:
        print(f"logcount: cannot read '{sys.argv[1]}': {e.strerror}", file=sys.stderr)
        return 1
    
    print(level_count)
    return 0
    


if __name__ == "__main__":
    sys.exit(main())
