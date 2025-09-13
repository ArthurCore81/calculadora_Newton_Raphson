from sympy import symbols, parse_expr, pi
x_sym = symbols('x')
equation_str = input("Digite a equação: ")
try:
  # x-(((4/3)*pi*(x**3)-30)/(4*pi*(x**2))) equação 
    equation = parse_expr(equation_str, local_dict={'x': x_sym, 'pi': pi})
    print(f"Equação inserida: {equation}")
    x_value = float(input("Digite o valor inicial para x: "))
    tol = 0.0000001 
    max_iter = 100 
    for i in range(max_iter)
        numeric_result = equation.subs({x_sym: x_value, pi: 3.14159}).evalf()
        x_new = float(numeric_result) 
        if abs(x_new - x_value) < tol:  
            print(f"Raiz encontrada: {x_new}")
            print(f"Convergiu em {i+1} iterações.")
            break
        x_value = x_new 
    else:
        print("Número máximo de iterações atingido. Solução pode não ser precisa.")

except Exception as e:
    print(f"Erro ao analisar a equação: {e}")