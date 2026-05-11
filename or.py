import numpy as np
from sklearn.neural_network import MLPClassifier
#inputs
X=np.array([[0,0],[0,1],[1,0],[1,1]])
#or output
y_OR=np.array([0,1,1,1])

#train model
model=MLPClassifier(hidden_layer_sizes=(2,),activation="logistic" ,solver="lbfgs",random_state=42,max_iter=1000)
model.fit(X,y_OR)

#prediction
ypred=model.predict(X)

#for loop for norgate
print("Nor Gate")
for i in range(len(X)):
       print(X[i],"->",ypred[i])
        
        
        
#output of Nor
y_nor=np.array([1,0,0,0])

#train model for nor gate
model.fit(X,y_nor)

#prediction
ypredNor=model.predict(X)

#for loop for Nor Gate
print("Nor Gate")
for i in range(len(X)):
    print(X[i],"->",ypredNor[i])
