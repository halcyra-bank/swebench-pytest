import numpy as np
from unittest.mock import patch

@patch('os.getcwd', new=np.array([-5.5, 3.0]))
def test_something():
    pass

if __name__ == '__main__':
    import pytest
    pytest.main(['test_reproduce.py'])