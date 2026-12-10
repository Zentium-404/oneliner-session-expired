import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    text = (
        "Your session has expired, and with it the cart, the discount, "
        "and roughly my will to start over.\n"
    )
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(text)
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
