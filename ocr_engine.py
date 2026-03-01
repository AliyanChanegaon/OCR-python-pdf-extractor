from paddleocr import PaddleOCR

ocr = PaddleOCR(use_angle_cls=True, lang="en")

def run_ocr(image):

    result = ocr.ocr(image, cls=True)

    blocks = []

    for line in result:
        for word in line:
            box, (text, score) = word

            x = box[0][0]
            y = box[0][1]

            blocks.append({
                "text": text.strip(),
                "x": x,
                "y": y,
                "score": score
            })

    return blocks