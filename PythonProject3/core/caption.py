from vision import describe_image

def generate_caption(image_path: str) -> str:
    caption = describe_image(image_path)
    return f"📷 На изображении: {caption}"
