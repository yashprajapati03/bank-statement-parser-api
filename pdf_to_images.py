import os

from pdf2image import convert_from_path

DEFAULT_DPI = 300


def convert_pdf_to_images(
    pdf_path: str,
    output_folder: str = "images"
) -> str:
    """
    Convert every page of a PDF into PNG images.

    Args:
        pdf_path (str): Path to the PDF file.
        output_folder (str): Folder where images will be saved.

    Returns:
        str: Path of the output image folder.
    """

    os.makedirs(output_folder, exist_ok=True)

    images = convert_from_path(pdf_path, dpi=DEFAULT_DPI)

    for i, image in enumerate(images):

        image_path = os.path.join(output_folder, f"page_{i + 1}.png")

        image.save(image_path, "PNG")

    return output_folder
