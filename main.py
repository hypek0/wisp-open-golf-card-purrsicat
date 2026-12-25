"""Copy the bundled PNG image to the output directory."""
import os


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(script_dir, "entry.png")
    with open(source_path, "rb") as source_file:
        image_bytes = source_file.read()

    assert image_bytes.startswith(b"\x89PNG\r\n\x1a\n")
    assert 1 <= len(image_bytes) <= 1048576

    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as output_file:
        output_file.write(image_bytes)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
