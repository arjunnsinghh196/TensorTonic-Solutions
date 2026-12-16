import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if max_len is None:
       max_len=max([len(s) for s in seqs],default=0) 

    result = np.full((len(seqs),max_len),pad_value)

    for i in range(len(seqs)):
        for j in range(min(len(seqs[i]), max_len)):
            result[i][j]=seqs[i][j]

    return result
    # Your code here
    pass