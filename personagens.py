from game import *

#-------------- Criação do Herói --------------#

#Posição do heroi
hero = Actor("hero_idle1")
hero.pos = heroi_posicao_inicial
hero.vy = velocidade_y_inicial
hero.vx = velocidade_x_inicial

#Actor da bandeira
meta = Actor("goal__animation_0")
#Posição do objeto na posição definida
meta.left, meta.top = objetivo_posicao
meta.frame = 0

#-------------- Criação dos Inimigos --------------#
inimigos = []

def criar_inimigo(inimigo_nome, inimigo_posicao_esquerda, inimigo_posicao_abaixo, inimigo_vx):
    #Cria um actor para o arquivo de imagem
    inimigo = Actor(f'{inimigo_nome}_0')

    #Posiciona o inimigo na posição desejada
    inimigo.baixo = inimigo_posicao_abaixo * tamanho
    inimigo.esquerda = inimigo_posicao_esquerda * tamanho   

    #Adiciona um atributo para controlar o frame individual da animação
    inimigo.frame = 0

    #Coloca velocidade horizontal de cada inimigo
    inimigo.vx = inimigo_vx

    #captura posicição inicial da esquerda do inimigo
    inimigo.startleft = inimigo.left

    #Insere o inimigo na lista de inimigos
    inimigos.append(inimigo)

criar_inimigo("monstrinho de garra 1", 10, 11, 0)
criar_inimigo("monstrinho de garra 2", 18, 10, 0)
criar_inimigo("monstrinho de fogo 1", 24, 4, velocidade_andar3)                   
criar_inimigo("monstrinho que voa", 0, 4, velocidade_andar2)