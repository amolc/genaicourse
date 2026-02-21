# Topic: NumPy
import numpy as np

# Arrays
a = np.array([1, 2, 3])
M = np.array([[1, 2], [3, 4]])

# Vectorized operations
vsum = a + np.array([4, 5, 6])
vscale = a * 2

# Broadcasting
row = np.array([10, 20])
Mb = M + row  # adds row to each row of M

# Mathematical functions
mean_a = np.mean(a)
exp_a = np.exp(a)
log_a = np.log(a)
max_M = np.max(M)

# Random module
np.random.seed(42)
r_uniform = np.random.rand(3)       # [0,1) floats
r_int = np.random.randint(0, 10, size=5)
r_normal = np.random.normal(loc=0, scale=1, size=(2, 2))
choice = np.random.choice([10, 20, 30], size=3, replace=True)
