import os

TEXT = "High noon on the living room rug: a robot vacuum draws its bristles, one sock refuses to blink, and nobody notices the cat's tail resting on the start button."


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_line(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), TEXT)


if __name__ == "__main__":
    main()
