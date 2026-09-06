import json
import sys

from catalog import list_items


def main():
    items = json.load(sys.stdin)
    print(json.dumps(list_items(items)))


if __name__ == "__main__":
    main()
