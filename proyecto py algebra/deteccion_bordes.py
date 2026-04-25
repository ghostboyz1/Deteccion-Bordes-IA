import cv2
import numpy as np

# 1. Cargamos la imagen
imagen = cv2.imread('tu_carro.jpg', 0)

# 2. REDIMENSIONAR (Esto es clave para que los bordes se vean)
# La ponemos más pequeña para que el filtro resalte mejor
imagen = cv2.resize(imagen, (800, 500)) 

# 3. Kernel de Sobel (más fuerte para bordes verticales)
kernel = np.array([[-1, 0, 1],
                   [-2, 0, 2],
                   [-1, 0, 1]])

# 4. Aplicamos la Convolución
bordes = cv2.filter2D(imagen, -1, kernel)

# 5. Mostramos el resultado
cv2.imshow('Bordes Detectados', bordes)
cv2.waitKey(0)
cv2.destroyAllWindows()