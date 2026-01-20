import cv2
import numpy as np

# Carregar imagem colorida (BGR no OpenCV)
imagem_colorida = cv2.imread("lena.png")

# Converter para níveis de cinza
imagem_cinza = cv2.cvtColor(imagem_colorida, cv2.COLOR_BGR2GRAY)

# Binarização (preto e branco)
limiar = 127
_, imagem_binaria = cv2.threshold(imagem_cinza, limiar, 255, cv2.THRESH_BINARY)

# Exibir resultados
cv2.imshow("Imagem Colorida", imagem_colorida)
cv2.imshow("Imagem em Tons de Cinza", imagem_cinza)
cv2.imshow("Imagem Binarizada", imagem_binaria)

cv2.waitKey(0)
cv2.destroyAllWindows()
