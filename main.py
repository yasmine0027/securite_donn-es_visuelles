import cv2

from dct import dct2, idct2
from watermark import generate_watermark
from QIM import embed_qim, extract_qim
from attacks import add_noise
from utils import compute_psnr, compute_ber

# 1. Lire image
image = cv2.imread("image.tif", cv2.IMREAD_GRAYSCALE)

# 2. DCT
coeffs = dct2(image)

# 3. watermark
watermark = generate_watermark(1000)

# 4. insertion
coeffs_mod = embed_qim(coeffs, watermark)

# 5. reconstruction image tatouée
image_watermarked = idct2(coeffs_mod)

# 6. attaque
image_attacked = add_noise(image_watermarked)

# 7. DCT après attaque
coeffs_attacked = dct2(image_attacked)

# 8. extraction
extracted = extract_qim(coeffs_attacked, 1000)

# 9. évaluation
psnr_value = compute_psnr(image, image_watermarked)
ber_value = compute_ber(watermark, extracted)

print("PSNR:", psnr_value)
print("BER:", ber_value)

# affichage
cv2.imshow("Original", image)
cv2.imshow("Watermarked", image_watermarked.astype('uint8'))
cv2.imshow("Attacked", image_attacked.astype('uint8'))

cv2.waitKey(0)
cv2.destroyAllWindows()