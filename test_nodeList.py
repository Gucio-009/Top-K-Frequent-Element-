import pytest
from nodeList import NodeList

@pytest.fixture
def node_list():
    return NodeList(-1, -1)

#
def test_put(node_list):
    node_list.put(2, 13) 
    node_list.put(1001, 14)
    node_list.put(3001, 15)  
    node_list.put(3, 2)
    assert node_list.get(1001) == 14
    assert node_list.get(3001) == 15
    assert node_list.get(2) == 13
    assert node_list.get(3) == 2
    node_list.put(3001, 16)
    assert node_list.get(3001) == 16
    
    assert node_list.sum() == 45
    assert node_list.values() == [13, 14, 16, 2]
    assert node_list.count() == 4
    assert node_list.items() == [(2, 13), (1001, 14), (3001, 16), (3, 2)]
    
    
    
def test_get(node_list):
    node_list.put(1, 13) 
    node_list.put(1001, 14)
    node_list.put(3001, 15)
    node_list.put(3, 2)
    
    assert node_list.get(1001) == 14
    assert node_list.get(3001) == 15
    assert node_list.get(1) == 13
    assert node_list.get(3) == 2
    node_list.put(1, 15)
    assert node_list.get(1) == 15
    
    node_list.remove(3)
    
    with pytest.raises(KeyError):
        node_list.get(3)
    
    with pytest.raises(KeyError):
        node_list.get(-1)
        
def test_remove(node_list):
    node_list.put(1, 1) 
    node_list.put(2, 2)
    node_list.put(3, 3)
    node_list.put(4, 4)
    node_list.put(1001, 5) 
    node_list.put(1002, 6)
    node_list.put(1003, 7)
    node_list.put(1004, 8)
    node_list.put(2001, 9) 
    node_list.put(2002, 10)
    node_list.put(2003, 11)
    node_list.put(2004, 12)
    node_list.put(3001, 13) 
    node_list.put(3002, 14)
    node_list.put(3003, 15)
    node_list.put(3004, 16)
    
    node_list.remove(1)
    node_list.remove(1002)
    node_list.remove(2003)
    node_list.remove(3004)
    
    with pytest.raises(KeyError):
        node_list.get(1)
    with pytest.raises(KeyError):
        node_list.get(1002)
    with pytest.raises(KeyError):
        node_list.get(2003)
    with pytest.raises(KeyError):
        node_list.get(3004)
        
    assert node_list.get(2) == 2
    assert node_list.get(1001) == 5
    assert node_list.get(1003) == 7
    assert node_list.get(3003) == 15
    
    assert node_list.count() == 12
        
    
    