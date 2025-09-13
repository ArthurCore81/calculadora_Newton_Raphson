# 📘 Calculadora de Newton-Raphson  

Este projeto é uma **calculadora interativa** que utiliza o **método de Newton-Raphson** para encontrar raízes de equações não lineares, implementada em **Python** com auxílio da biblioteca **SymPy**.  

O método de Newton-Raphson é uma técnica numérica iterativa para resolver equações do tipo:  

\[
f(x) = 0
\]

Ele é amplamente utilizado por sua rapidez na convergência, desde que se forneça um **chute inicial** próximo da solução.  

## 🚀 Como funciona o código  

1. O programa solicita ao usuário uma **equação matemática** em função de `x`.  
   - Exemplo:  
     ```text
     x-(((4/3)*pi*(x**3)-30)/(4*pi*(x**2)))
     ```

2. A equação é interpretada pela biblioteca `sympy.parse_expr`, que transforma a string digitada em uma expressão simbólica.  

3. O usuário informa um **valor inicial para x**, que servirá como ponto de partida para o método de Newton-Raphson.  

4. O programa itera até encontrar a raiz, seguindo o critério:  
   |x_{n+1} - x_n| 

5. Se a tolerância for atingida, o programa mostra:  
   - ✅ A raiz encontrada  
   - 🔁 O número de iterações necessárias  

6. Se o método não convergir no número máximo de iterações, o programa avisa que a solução pode não ser precisa.  

## 📝 Exemplo de uso  

### Entrada:
```text
Digite a equação: x-(((4/3)*pi*(x**3)-30)/(4*pi*(x**2)))
Digite o valor inicial para x: 2
```
### Saida:
```
Equação inserida: x - ((4*pi*x**3/3 - 30)/(4*pi*x**2))
Raiz encontrada: 1.336504643
Convergiu em 6 iterações.
```
📌 Observações importantes

O método de Newton-Raphson nem sempre converge.

É necessário escolher um valor inicial próximo da raiz real.

Se a função tiver derivada muito pequena ou oscilações, pode não convergir.

Atualmente, o código não calcula a derivada de f(x) para aplicar o método de forma clássica.

Em vez disso, ele assume que o usuário já fornece uma fórmula iterativa no formato de Newton-Raphson.

Exemplo:
x - f(x)/f'(x)

Onde f(x) é a função original.

▶️ Como executar

Instale as dependências:

pip install sympy

Rode o programa:

python newton_raphson.py

Digite a equação e o valor inicial quando solicitado.

