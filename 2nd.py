import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('./data.csv')
#print(df.head(5))

#print(df['Hours'])

def visualize( X, t):
    plt.scatter(X,t)
    plt.title('data')
    plt.xlabel('hours')
    plt.ylabel('marks')
    plt.show()

d= 1
X_ori = np.array(df['Hours']).reshape(-1,d)
#print (X.shape)

t = np.array(df['Scores']).reshape(-1,1)
print (X_ori.shape, t.shape)
N = X_ori.shape[0]
visualize(X_ori,t)

X = np.append(X_ori ,np.zeros([N,1]), axis = 1)

#print(X.shape)

w = np.zeros([d+1,1])
print(X.shape, t.shape , w.shape)


lr = 0.01
niter = 30
losses = []
for i in range(niter):
    #calculate derivative dw = 1/N X^T (y-t)
    y = np.dot(X,w)
    dw = 1/N * np.dot(X.T, y-t)
   
    #update the weight
    w = w - lr * dw
    
    #calculate the predictions
    y = np.dot(X, w)
    
    # Calculate loss 
    L = (1 / (2 * N)) * np.dot((y - t).T ,  y-t)
    losses.append(L.item())
    
    #print(x.shape)
  
   
#xvals = np.array(range(niter))


plt.plot(list(range(niter)), losses)
plt.show()
