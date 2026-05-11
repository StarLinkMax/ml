#and nand
import numpy as np
from sklearn.neural_network import MLPClassifier

# Inputs
X = np.array([[0,0], [0,1], [1,0], [1,1]])

# AND Gate Output
y_and = np.array([0,0,0,1])

# Train Model
model = MLPClassifier(hidden_layer_sizes=(2,),activation="logistic" ,solver="lbfgs",random_state=42, max_iter=1000)
model.fit(X, y_and)

# Prediction
pred = model.predict(X)

print("AND Gate")
for i in range(len(X)):
    print(X[i], "->", pred[i])


# NAND Gate Output
y_nand = np.array([1,1,1,0])

# Train Model
model.fit(X, y_nand)

# Prediction
pred = model.predict(X)

print("\nNAND Gate")
for i in range(len(X)):
    print(X[i], "->", pred[i])
