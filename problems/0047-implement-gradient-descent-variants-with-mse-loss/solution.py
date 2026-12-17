import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    weights = np.asarray(weights, dtype=float).copy()

    m = X.shape[0]

    for i in range(n_epochs):

        if method == 'batch':
            k = m
            gradient = (2/k) * X.T @ (X @ weights - y) 
            weights -= learning_rate * gradient

        elif method == 'stochastic':
            for j in range(m):
                X_batch = X[j:j+1]
                y_batch = y[j:j+1]

                k = len(y_batch)

                gradient = (2/k) * X_batch.T @ (X_batch @ weights - y_batch) 
                weights -= learning_rate * gradient  
        
        elif method == 'mini_batch':
            for start in range(0, m, batch_size):
                end = start + batch_size

                X_batch = X[start:end]
                y_batch = y[start:end]

                k = len(y_batch)

                gradient = (2/k) * X_batch.T @ (X_batch @ weights - y_batch) 
                weights -= learning_rate * gradient                

    return weights