"""Golden retriever says no to the messy sofa cushion explosion."""
import os
import sys

def main():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    with open(entry_path, "rb") as f:
        data = f.read()
    assert data[:2] == b"\xff\xd8", "Not a JPEG file"
    os.makedirs("/output", exist_ok=True)
    out_path = "/output/entry.png"
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"Wrote {len(data)} bytes to {out_path}")

if __name__ == "__main__":
    main()