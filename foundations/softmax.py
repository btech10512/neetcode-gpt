import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        # return np.round(your_answer, 4)
        z -= max(z)
        exponent_arr = np.exp(z)
        sums = np.sum(exponent_arr)
        exponent_arr /= sums
        arr = np.round(exponent_arr,4)
        return arr
        pass
