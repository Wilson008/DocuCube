from PIL import Image
import os

def jpg_to_pdf(input_path: str, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    image = Image.open(input_path)
    if image.mode != "RGB":
        image = image.convert("RGB")

    image.save(output_path, "PDF", resolution=300.0)
    print(f"Saved: {output_path}")

if __name__ == "__main__":
    jpg_to_pdf("input/repo_collection_process.jpg", "output/repo_collection_process.pdf")