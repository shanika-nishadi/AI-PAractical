C:\Users\dcsuser>python
Python 3.15.1 (tags/v3.15.1:c37e74c, Oct 21 2026, 06:24:08) [MSC v.1951 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> import numpy as np
>>> a = np.array([1,2,3])
>>> print(a)
[1 2 3]
>>> a.shape
(3,)
>>> a = np.array([[1,2,3], [4,5,6]])
>>> a
array([[1, 2, 3],
       [4, 5, 6]])
>>> a.shape
(2, 3)
>>> a = np.random.randn(5)
>>> a
array([-0.49866604,  0.83812893, -0.52901415, -0.39833156, -0.66413733])
>>> a = np.random.randn(5000)
>>> a.mean()
np.float64(0.015475759082849776)
>>> a = np.random.randn(50000)
>>> a.mean()
np.float64(0.005058970457044652)
>>> a = np.random.randn(5)
>>> a.shape
(5,)
>>> a = np.random.randn([5,4])
Traceback (most recent call last):
  File "<python-input-15>", line 1, in <module>
    a = np.random.randn([5,4])
  File "numpy/random/mtrand.pyx", line 1310, in numpy.random.mtrand.RandomState.randn
  File "numpy/random/mtrand.pyx", line 1470, in numpy.random.mtrand.RandomState.standard_normal
  File "numpy/random/_common.pyx", line 659, in numpy.random._common.cont
TypeError: 'list' object cannot be interpreted as an integer
>>> a = np.random.randn(5,4)
>>> a.shape
(5, 4)

---------------------------------------------

 a = np.random.randn(5,4)
>>> a.shape
(5, 4)
>>> a = np.random.randn(10)
>>> a.shape
(10,)
>>> b = a.reshape(5,2)
>>> b.shape
(5, 2)
>>> b = a.reshape(-1, 5)
>>> a.shape
(10,)
>>> b = a.reshape(5, -1)
>>> b.shape
(5, 2)
>>> b = a.reshape(5, -1)
>>> a.shape
(10,)

>>>
 a = np.array([[1,2],[3,4]])
>>> a
array([[1, 2],
       [3, 4]])
>>> b = np.array([[5,6]])
>>> b
array([[5, 6]])
>>> c = np.append(a,b, axis=0)
>>> c
array([[1, 2],
       [3, 4],
       [5, 6]])
>>>
-----------------------------------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt 

np.random.seed(100)
#print(np.random.randn(1))
#print(np.random.randn(1))


def plot(x,y): 
    plt.scatter(x,y)
    plt.title('Data')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
    
m = 20 # number of data points
n = 1  # number of features 

x = np.random.randn(m,1)
y = 2*x + 1 + 0.3*np.random.randn(m,1)
X =  np.append(x, np.ones([m,1]), axis=1)
#print(y)

#plot data

#plot (x, y)

#print(x.shape , y.shape)


print(x.shape, y.shape, X.shape)
>>>import numpy as np
import matplotlib.pyplot as plt 

np.random.seed(100)
#print(np.random.randn(1))
#print(np.random.randn(1))


def plot(x,y,y_hat): 
    
    plt.plot(x,y, 'b.')
    if y_hat is not None:
        plt.plot(x,y_hat, 'r*')
        
    plt.title('Data')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()
    
m = 20 # number of data points
n = 1  # number of features 

x = np.random.randn(m,1)
y = 2*x + 1 + 0.3*np.random.randn(m,1)
X =  np.append(x, np.ones([m,1]), axis=1)
#print(y)

#plot data

#plot (x, y)

#print(x.shape , y.shape)


#print(x.shape, y.shape, X.shape)

#-----------------------------
#X1 = X.T
#X2 = np.dot(X1,X)
#X3 = numpy.linalg.inv(X2)

#X4 = np.dot(X3,X1)

#X5 = np.dot(X4,y)

#-------------------------
theta = np.dot(np.linalg.inv(np.dot(X.T,X)),np.dot(X.T,y))

y_hat = np.dot(X,theta)
plot(x,y, y_hat)

print(theta)

mse = np.mean((y - y_hat)**2)
print(mse)

