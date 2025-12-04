from src.main import elevar

def test_elevar_basico():
    assert elevar(2, 3) == 8
    assert elevar(5, 0) == 1
    assert elevar(3, 2) == 9
    
def test_elevar_negativo():
    assert elevar(2, -2) == 0.25
    assert elevar(10, -1) == 0.1
    
def test_elevar_cero():
    assert elevar(0, 5) == 0
    assert elevar(0, 0) == 1