import pandas as pd
from sklearn.model_selection import train_test_split
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df=pd.read_csv(url)

#data load succesfully

print("data load succesfully")
print(df.head())

#Feature extraction

df["FamilySize"]=df['SibSp']+df['Parch']+1

#Data cleaning
df['Age'].fillna(df['Age'].median() ,inplace=True)
df["Fare"].fillna(df["Fare"].median(),inplace=True)

#3Select feature and target
X=df[['Pclass', 'Age', 'Fare', 'FamilySize']]
y=df['Survived']

print("\n Selected Feature")
print(X.head())


# 5. Split Dataset into Training and Testing
X_train,X_test,y_train,y_test= train_test_split(
 X,y,
test_size=0.2,
random_state=42

)


#6 traing data shape and test data shape
print('\n Training data shape')
print(X_train.shape)

print('\n Testing data shape')
print(X_test.shape)


# 7. Display Training Samples
print("\nTraining Features")
print(X_train.head())

print("\nTraining Target")
print(y_train.head())
