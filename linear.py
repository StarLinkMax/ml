import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

#load data
url="https://raw.githubusercontent.com/AnnaShestova/salary-years-simple-linear-regression/master/Salary_Data.csv"
df=pd.read_csv(url)
print(df.head())

#extract feature and traget
X=df[["YearsExperience"]]
y=df["Salary"]

#split data
X_train,X_test,y_train, y_test=train_test_split(
X,y,test_size=0.2,random_state=42
)

#model train
model=LinearRegression()
model.fit(X_train,y_train)
#prediction
Y_pred=model.predict(X_test)

#visulation
plt.scatter(X,y)
plt.scatter(X_train, y_train, color='royalblue', label='Training Data')
plt.scatter(X_test, y_test, color='red', s=80, label='Testing Data')
plt.plot(X_train, model.predict(X_train), color='darkgreen', linewidth=2, label='Best Fit Line')
plt.xlabel("exp")
plt.ylabel("salary")
plt.title("simple linear regression")
plt.show()

#accuracy
c =model.intercept_
m= model.coef_[0]

Accuracy=r2_score(X_test,Y_pred)
print("Accuracy:",Accuracy)
print(f"Regression Equation: y = {m:.2f}x + {c:.2f}")
print("intercept:",c)
print("coefficient:",m )

#custom prediction
exp=[[5]]
salary=model.predict(exp)
print("salary after 5 years",salary)
