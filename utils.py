import numpy as np
from skimage.metrics import peak_signal_noise_ratio as psnr

def compute_psnr(original, modified):
    return psnr(original, modified)

def compute_ber(original, extracted):
    original = np.array(original, dtype=np.uint8)
    extracted = np.array(extracted, dtype=np.uint8)

    b1 = np.unpackbits(original)
    b2 = np.unpackbits(extracted)

    errors = np.sum(b1 != b2)
    return errors / len(b1)