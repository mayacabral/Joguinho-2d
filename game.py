#------- CONSTANTES -------#

# Tijolos do cenário
tamanho = 64
linhas = 15
colunas = 30

largura = colunas * tamanho
altura = linhas * tamanho   
titulo = "Jogo de Plataforma"

# Constantes física do jogo 
gravidade = 0.5
velocidade_y_inicial = 0
velocidade_x_inicial = 0
força_do_pula = -15
velocidade_horizontal = 5

#animações  
#herois
animacao_parado = 0.1
animacao_andando = 0.1

#monstrinho de garra 
velociadade_ataque1 = 0.2

#mostrinho que voa
velocidade_andar2 = 5
velocidade_animacao_andar2 = 0.1
animacao_andando2 = 0.1

#monstrinho de fogo
velocidade_andar3 = 5
velocidade_animacao_andar3 = 0.1
animacao_andando3 = 0.1
distancia_min = 18 * tamanho
distancia_max = 26 * tamanho
animacao_andando3 = 0.1

#Objetivo do jogo
objetivo_animacao = 0.1
objetivo_posicao = (2 * tamanho, 5 * tamanho)

#posicao inicial do heroi
heroi_posicao_inicial = tamanho, altura/2


