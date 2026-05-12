from app import verificar_maioridade

def test_adulto():
    assert verificar_maioridade(25) is True
    
def test_menor():
    assert verificar_maioridade(10) is False
    
# PARA MATAR O MUTANTE, você precisaria deste teste (adicione no vídeo):
# def test_limite():
#     assert verificar_maioridade(18) is True