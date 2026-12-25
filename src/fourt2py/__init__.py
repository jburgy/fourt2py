import numpy as np

from ._fourt import fourt as _fourt

__all__ = ["fourt"]


def fourt(data, isign=1, iform=1):
    """Multidimensional FFT of a complex array using Singleton's FOURT.

    The Fortran `nn` argument is derived from `data.shape`.  FOURT's first
    subscript varies fastest, which is numpy's last axis, hence the reversal.
    The transform is unnormalized for `isign=1` and scaled by 1/N for
    `isign=-1`.  A new array of the same shape as `data` is returned.
    """
    data = np.asarray(data, dtype=complex)
    nn = np.array(data.shape[::-1], dtype=np.int32)
    flat = np.ascontiguousarray(data).ravel()
    return _fourt(flat, nn, isign, iform).reshape(data.shape)
