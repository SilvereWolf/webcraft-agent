"""List visible labels with standalone slash dividers for human review; never edit input."""
import sys


def main():
    for number, line in enumerate(sys.stdin, 1):
        label = line.rstrip("\r\n")
        if any(token and not token.strip("/") for token in label.split()):
            print(f"{number}: {label}")


if __name__ == "__main__":
    main()
