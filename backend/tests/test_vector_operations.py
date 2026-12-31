from services.semantic_search import dot_product
import pytest

def test_dot_product():
    assert dot_product(
        [1, 2, 3], 
        [4, 5, 6]
    ) == 32

    assert dot_product(
        [1, 0], 
        [0, 1]
    ) == 0

    assert dot_product(
        [1, 0], 
        [1, 0]
    ) == 1

    assert dot_product(
        [1, 0], 
        [-1, 0]
    ) == -1

    assert dot_product(
        [0, 0], 
        [1, 2]
    ) == 0

    with pytest.raises(ValueError):
        dot_product(
            [1, 2], 
            [1, 2, 3]
        )

