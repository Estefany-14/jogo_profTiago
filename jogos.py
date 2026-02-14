import pygame
import sys
import time

pygame.init()

LARGURA, ALTURA = 1000, 600
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo de Perguntas - Desenvolvimento de Sistemas")

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
AZUL = (70, 130, 255)
VERDE = (50, 200, 100)
VERMELHO = (200, 50, 50)

FONTE = pygame.font.SysFont("arial", 24)
FONTE_TITULO = pygame.font.SysFont("arial", 42)

def texto(txt, fonte, cor, x, y):
    img = fonte.render(txt, True, cor)
    TELA.blit(img, (x, y))

def tela_inicial():
    while True:
        TELA.fill(BRANCO)
        texto("JOGO DE PERGUNTAS", FONTE_TITULO, AZUL, 300, 200)
        texto("Pressione ENTER para começar", FONTE, PRETO, 350, 280)
        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_RETURN:
                return

def salvar_ranking(pontos):
    with open("ranking.txt", "a", encoding="utf-8") as arq:
        arq.write(f"Pontos: {pontos}\n")

def jogar_fase(perguntas, numero_fase):
    estrelas = 3
    erros = 0
    pontos = 0

    for q in perguntas:
        respondido = False
        while not respondido:
            TELA.fill(BRANCO)

            texto(f"FASE {numero_fase}", FONTE_TITULO, AZUL, 430, 20)
            texto(q["p"], FONTE, PRETO, 50, 120)

            y = 200
            for op in q["o"]:
                texto(op, FONTE, PRETO, 80, y)
                y += 45

            texto(f"⭐ Estrelas: {estrelas}", FONTE, AZUL, 800, 30)
            texto(f"❌ Erros: {erros}/5", FONTE, VERMELHO, 800, 70)

            pygame.display.update()

            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if e.type == pygame.KEYDOWN:
                    if e.unicode.upper() in ["A", "B", "C", "D"]:
                        if e.unicode.upper() == q["r"]:
                            estrelas += 1
                            pontos += 10
                        else:
                            estrelas -= 1
                            erros += 1
                        respondido = True

            if erros == 5:
                return False, pontos

        time.sleep(0.3)

    return True, pontos

def tela_mensagem(msg, cor):
    TELA.fill(BRANCO)
    texto(msg, FONTE_TITULO, cor, 200, 260)
    pygame.display.update()
    time.sleep(2)


fase1 = [
    {"p": "O que é um algoritmo?",
     "o": ["A) Programa", "B) Sequência de passos", "C) Erro", "D) Hardware"],
     "r": "B"},
    {"p": "Qual comando imprime algo em Python?",
     "o": ["A) echo()", "B) show()", "C) print()", "D) write()"],
     "r": "C"},
    {"p": "Qual tipo guarda números inteiros?",
     "o": ["A) float", "B) string", "C) int", "D) bool"],
     "r": "C"},
    {"p": "Qual símbolo inicia comentário em Python?",
     "o": ["A) //", "B) #", "C) --", "D) /*"],
     "r": "B"},
    {"p": "Qual estrutura repete código?",
     "o": ["A) if", "B) else", "C) for", "D) print"],
     "r": "C"},
    {"p": "True e False são do tipo:",
     "o": ["A) int", "B) float", "C) bool", "D) str"],
     "r": "C"},
    {"p": "Qual operador significa igualdade?",
     "o": ["A) =", "B) ==", "C) !=", "D) <"],
     "r": "B"},
    {"p": "O que é uma variável?",
     "o": ["A) Erro", "B) Valor fixo", "C) Espaço na memória", "D) Função"],
     "r": "C"},
    {"p": "Qual é um banco de dados?",
     "o": ["A) HTML", "B) CSS", "C) MySQL", "D) Python"],
     "r": "C"},
    {"p": "Qual função lê dados do usuário?",
     "o": ["A) read()", "B) scan()", "C) input()", "D) print()"],
     "r": "C"}
]

fase2 = [
    {"p": "Qual estrutura usa chave-valor?",
     "o": ["A) list", "B) tuple", "C) dict", "D) set"],
     "r": "C"},
    {"p": "Palavra-chave para criar função?",
     "o": ["A) func", "B) def", "C) function", "D) lambda"],
     "r": "B"},
    {"p": "Resultado de 2 ** 3?",
     "o": ["A) 6", "B) 8", "C) 9", "D) 5"],
     "r": "B"},
    {"p": "Qual comando encerra um loop?",
     "o": ["A) stop", "B) exit", "C) break", "D) end"],
     "r": "C"},
    {"p": "Função do return?",
     "o": ["A) Imprimir", "B) Criar variável", "C) Retornar valor", "D) Parar programa"],
     "r": "C"},
    {"p": "len('Python') retorna:",
     "o": ["A) 5", "B) 6", "C) 7", "D) 8"],
     "r": "B"},
    {"p": "Comando SQL cria tabela:",
     "o": ["A) MAKE", "B) NEW", "C) CREATE TABLE", "D) INSERT"],
     "r": "C"},
    {"p": "Qual é imutável?",
     "o": ["A) list", "B) dict", "C) tuple", "D) set"],
     "r": "C"},
    {"p": "Operador diferente:",
     "o": ["A) ==", "B) =", "C) !=", "D) <"],
     "r": "C"},
    {"p": "CRUD significa:",
     "o": ["A) Create Read Update Delete",
           "B) Code Run Update Debug",
           "C) Control Read Use Debug",
           "D) Create Remove Use Delete"],
     "r": "A"}
]

fase3 = [
    {"p": "print(type(5/2)) retorna:",
     "o": ["A) int", "B) float", "C) str", "D) bool"],
     "r": "B"},
    {"p": "ACID significa:",
     "o": ["A) Atomicidade Consistência Isolamento Durabilidade",
           "B) Acesso Controle Índice Dados",
           "C) Algoritmo Código Interface Dados",
           "D) Nenhuma"],
     "r": "A"},
    {"p": "Tratamento de exceção:",
     "o": ["A) if", "B) for", "C) try/except", "D) def"],
     "r": "C"},
    {"p": "JOIN no SQL serve para:",
     "o": ["A) Apagar dados", "B) Unir tabelas", "C) Criar banco", "D) Ordenar"],
     "r": "B"},
    {"p": "Busca binária tem complexidade:",
     "o": ["A) O(n)", "B) O(log n)", "C) O(n²)", "D) O(1)"],
     "r": "B"},
    {"p": "O que é uma API?",
     "o": ["A) Linguagem", "B) Banco de dados",
           "C) Interface de comunicação", "D) Sistema operacional"],
     "r": "C"},
    {"p": "Função anônima usa:",
     "o": ["A) def", "B) lambda", "C) anon", "D) function"],
     "r": "B"},
    {"p": "Remove tabela SQL:",
     "o": ["A) DELETE", "B) REMOVE", "C) DROP TABLE", "D) CLEAR"],
     "r": "C"},
    {"p": "Não permite duplicados:",
     "o": ["A) list", "B) tuple", "C) dict", "D) set"],
     "r": "D"},
    {"p": "Paradigma principal do Python:",
     "o": ["A) Lógico", "B) Funcional",
           "C) Orientado a Objetos", "D) Linear"],
     "r": "C"}
]


tela_inicial()

p_total = 0

for i, fase in enumerate([fase1, fase2, fase3], start=1):
    passou, pontos = jogar_fase(fase, i)
    p_total += pontos
    if not passou:
        tela_mensagem("💀 VOCÊ FOI REPROVADO 💀", VERMELHO)
        salvar_ranking(p_total)
        pygame.quit()
        sys.exit()
    tela_mensagem("FASE CONCLUÍDA!", VERDE)

salvar_ranking(p_total)
tela_mensagem(f"🏆 JOGO FINALIZADO! PONTOS: {p_total} 🏆", AZUL)

pygame.quit()
