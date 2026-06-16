import numpy as np
from sklearn.feature_selection import mutual_info_regression

# Datos de prueba (X: características continuas, y: objetivo continuo)
np.random.seed(42)
X = np.random.rand(100, 3)
# y depende fuertemente de la columna 0, un poco de la 1, y nada de la 2
y = X[:, 0]**2 + 0.5 * X[:, 1] + np.random.normal(0, 0.1, 100)

# Calcular Información Mutua para Regresión
mi_scores = mutual_info_regression(X, y, random_state=42)

# Mostrar resultados
for i, score in enumerate(mi_scores):
    print(f"Característica {i}: MI Score = {score:.4f}")
