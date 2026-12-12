def embed_qim(coeffs, watermark):
    flat = coeffs.flatten()

    for i in range(len(watermark)):
        if watermark[i] == 0:
            flat[i] = int(flat[i] / 2) * 2
        else:
            flat[i] = int(flat[i] / 2) * 2 + 1

    return flat.reshape(coeffs.shape)

def extract_qim(coeffs, size):
    flat = coeffs.flatten()
    watermark = []

    for i in range(size):
        watermark.append(flat[i] % 2)

    return watermark    