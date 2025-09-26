import random

# Cartas de exemplo
cartas = [
    {"nome": "Carro A", "velocidade": 180, "potencia": 120, "peso": 1200},
    {"nome": "Carro B", "velocidade": 200, "potencia": 150, "peso": 1100},
    {"nome": "Carro C", "velocidade": 170, "potencia": 100, "peso": 1000},
    {"nome": "Carro D", "velocidade": 220, "potencia": 200, "peso": 1300},
]

# Sorteio das cartas
carta_jogador = random.choice(cartas)
carta_computador = random.choice(cartas)

print("Sua carta:", carta_jogador)
print("Carta do computador:", carta_computador)

# Jogador escolhe atributo
atributo = input("Escolha um atributo (velocidade, potencia, peso): ")

valor_jogador = carta_jogador[atributo]
valor_pc = carta_computador[atributo]

print(f"Você: {valor_jogador} x Computador: {valor_pc}")

if valor_jogador > valor_pc:
    print("Você venceu! 🎉")
elif valor_jogador < valor_pc:
    print("Você perdeu! 😢")
else:
    print("Empate!")
