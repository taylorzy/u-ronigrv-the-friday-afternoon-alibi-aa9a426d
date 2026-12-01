from pathlib import Path
import sys

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))

if __name__ == '__main__':
    destination = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.txt'
    text = "I rounded payroll to the nearest million. Friday's executive checks look fine, which is as far as the test suite goes."
    write_entry(destination, text)