from scipy.fftpack import dct, idct
import numpy as np

def dct2(image):
    return dct(dct(image.T, norm='ortho').T, norm='ortho')

def idct2(coeff):
    return idct(idct(coeff.T, norm='ortho').T, norm='ortho')