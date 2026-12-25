import numpy as np
import pytest

from fourt2py import fourt


def test_fourt():
    a = np.zeros(15, dtype=complex)
    a[1] = 1
    a[3] = -1

    assert np.allclose(fourt(a), np.conjugate(np.fft.fft(a)))


@pytest.mark.parametrize("shape", [(15,), (4, 6), (3, 5, 4), (8, 8)])
def test_nn_derived_from_shape(shape):
    rng = np.random.default_rng(0)
    a = rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

    assert np.allclose(fourt(a, 1), a.size * np.fft.ifftn(a))
    assert np.allclose(a.size * fourt(a, -1), np.fft.fftn(a))
