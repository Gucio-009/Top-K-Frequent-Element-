import pytest
from hashMap import HashMap

@pytest.fixture
def hash_map():
    return HashMap()

#
def test_put(hash_map):
    hash_map.put(2001, 2001)
    hash_map.put(1001, 1)
    hash_map.put(1001, 1001)
    hash_map.put(1002, 1002)
    hash_map.put(1003, 1003)
    hash_map.put(3, 3)
    
    assert hash_map.get(15, 0) == 0
    assert hash_map.get(2001) == 2001
    assert hash_map.contains(2001) == True
    assert hash_map.get(1001) == 1001
    assert hash_map.contains(1001) == True
    
    assert hash_map.values() == [2001, 1001, 1002, 1003, 3]
    assert hash_map.items() == [(2001, 2001), (1001, 1001), (1002, 1002), (1003, 1003), (3, 3)]
    assert hash_map.sum() == 5010
    