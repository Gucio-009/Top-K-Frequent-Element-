from Top_K_Frequent_Elements import script

def test_script():
    assert set(script([1,2,2,3,3,3], 2)) == {2,3}
    assert script([7,7], 1) == [7]
    assert script([1,1,1,1,1,1,1], 1) == [1]