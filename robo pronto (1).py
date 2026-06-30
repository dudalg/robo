



import turtle

# Configuração da tela
tela = turtle.Screen()
tela.title("Campo de Futebol")
tela.bgcolor("darkgreen")

# Configuração do robô (tartaruga)
robo = turtle.Turtle()
robo.speed(0)
robo.color("white")
robo.pensize(3)


# Função para mover sem desenhar
def mover(x, y):
    robo.penup()
    robo.goto(x, y)
    robo.pendown()


# Desenha um retângulo
def retangulo(x, y, largura, altura):
    mover(x, y)
    robo.setheading(0)

    for _ in range(2):
        robo.forward(largura)
        robo.left(90)
        robo.forward(altura)
        robo.left(90)


# Desenha um círculo
def circulo(x, y, raio):
    mover(x, y - raio)
    robo.setheading(0)
    robo.circle(raio)


# Desenha um arco
def arco(x, y, raio, angulo):
    mover(x, y)
    robo.setheading(90)
    robo.circle(raio, angulo)


# ============================
# Campo principal
# ============================

retangulo(-300, -180, 600, 360)

# Linha do meio
mover(0, -180)
robo.setheading(90)
robo.forward(360)

# Círculo central
circulo(0, 0, 60)

# Marca do centro
mover(0, 0)
robo.dot(6)

# ============================
# Área esquerda
# ============================

retangulo(-300, -90, 90, 180)

# Pequena área esquerda
retangulo(-300, -45, 35, 90)

# Ponto do pênalti
mover(-240, 0)
robo.dot(6)

# Arco do pênalti esquerdo
mover(-240, -60)
robo.setheading(310)
robo.circle(60, 100)

# ============================
# Área direita
# ============================

retangulo(210, -90, 90, 180)

# Pequena área direita
retangulo(265, -45, 35, 90)

# Ponto do pênalti
mover(240, 0)
robo.dot(6)

# Arco do pênalti direito
mover(240, -60)
robo.setheading(130)
robo.circle(60, 100)

# ============================
# Escanteios
# ============================

# Superior esquerdo
mover(-300, 170)
robo.setheading(270)
robo.circle(10, 90)

# Inferior esquerdo
mover(-300, -170)
robo.setheading(0)
robo.circle(10, 90)

# Superior direito
mover(300, 170)
robo.setheading(180)
robo.circle(10, 90)

# Inferior direito
mover(300, -170)
robo.setheading(90)
robo.circle(10, 90)

# Esconde o robô
robo.hideturtle()

turtle.done()