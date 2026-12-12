import numpy as np

def add_noise(image):
    image_float = image.astype(np.float32)  # conversion propre

    noise = np.random.normal(0, 6, image.shape)

    noisy = image_float + noise

    noisy = np.clip(noisy, 0, 255)  # garder valeurs valides

    return noisy.astype(np.uint8)  # retour format image

#def jpeg_compression(image, quality=50):
    #encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), quality]
    #result, encimg = cv2.imencode('.tif', image, encode_param)
    #return cv2.imdecode(encimg, 1)