import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression 
from sklearn.metrics import r2_score

class LinearRegressionModel:
    def __init__(self,learning_rate=0.01,iterations=1000):
        self.learning_rate=learning_rate
        self.iterations=iterations
    
    def update_weight(self):
        y_hat=self.predict(self.X)
        
        dW=-2*(self.X.T).dot(self.Y-y_hat)/self.m
        db=-2*np.sum(self.Y-y_hat)/self.m
        
        self.W=self.W-self.learning_rate*dW
        self.b=self.b-self.learning_rate*db
        
        return self
    
    def forward(self,X,Y):
        #m样本数量 n特征数量
        self.m,self.n=X.shape #X为3*4的矩阵，shape返回（3,4）
        
        self.W=np.zeros(self.n)
        
        self.b=0
        
        self.X=X
        self.Y=Y
        
        for i in range(self.iterations):
            self.update_weight()
        return self
    
    def predict(self,X):
        return X.dot(self.W)+self.b

#读取数据
df=pd.read_csv('YearsExperience_Salary.csv')
X=df.iloc[:, :-1].values
Y=df.iloc[:, -1].values
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=0)
model=LinearRegressionModel(learning_rate=0.01,iterations=1000)

#进行训练
model.forward(X_train,Y_train)

#在testset上进行预测
Y_pred=model.predict(X_test)

#看一下预测结果
Y_pred=model.predict(X_test)
print("预测值",np.round(Y_pred[:3],2))
print("真实值",Y_test[:3])

#可视化
plt.scatter(X_test,Y_test,color='blue',label='Test Data')
plt.plot(X_test, Y_pred, color='red', linewidth=2, label='Prediction')
plt.xlabel('Years of Experience')
plt.ylabel('Salary')
plt.legend()
plt.show()


