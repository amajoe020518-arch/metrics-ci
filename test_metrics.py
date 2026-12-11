from metrics import largest, mean

def test_mean():
  assert mean([2, 4, 6]) == 4

def test_largest():
  assert largest([3, 9, 1}) == 9
  
