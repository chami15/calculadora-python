def calculadora():
    """
    Calculadora simples que realiza operações básicas:
    - Adição (+)
    - Subtração (-)
    - Multiplicação (*)
    - Divisão (/)
    - Potenciação (**)
    - Módulo (%)
    """
    
    print("=" * 40)
    print("        CALCULADORA SIMPLES")
    print("=" * 40)
    
    while True:
        print("\nOperações disponíveis:")
        print("1. Adição (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Potenciação (**)")
        print("6. Módulo (%)")
        print("7. Sair")
        
        try:
            opcao = input("\nEscolha uma operação (1-7): ").strip()
            
            if opcao == '7':
                print("Obrigado por usar a calculadora!")
                break
            
            if opcao not in ['1', '2', '3', '4', '5', '6']:
                print("Opção inválida! Escolha entre 1 e 7.")
                continue
            
            # Solicitar os números
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            
            # Realizar a operação
            if opcao == '1':
                resultado = num1 + num2
                operacao = "adição"
                simbolo = "+"
            elif opcao == '2':
                resultado = num1 - num2
                operacao = "subtração"
                simbolo = "-"
            elif opcao == '3':
                resultado = num1 * num2
                operacao = "multiplicação"
                simbolo = "*"
            elif opcao == '4':
                if num2 == 0:
                    print("Erro: Divisão por zero não é permitida!")
                    continue
                resultado = num1 / num2
                operacao = "divisão"
                simbolo = "/"
            elif opcao == '5':
                resultado = num1 ** num2
                operacao = "potenciação"
                simbolo = "**"
            elif opcao == '6':
                if num2 == 0:
                    print("Erro: Módulo por zero não é permitido!")
                    continue
                resultado = num1 % num2
                operacao = "módulo"
                simbolo = "%"
            
            # Exibir resultado
            print(f"\nResultado da {operacao}:")
            print(f"{num1} {simbolo} {num2} = {resultado}")
            
        except ValueError:
            print("Erro: Digite apenas números válidos!")
        except KeyboardInterrupt:
            print("\n\nCalculadora encerrada pelo usuário.")
            break
        except Exception as e:
            print(f"Erro inesperado: {e}")

def calculadora_rapida():
    """
    Função para cálculos rápidos via linha de comando
    """
    print("Calculadora Rápida - Digite 'sair' para encerrar")
    
    while True:
        try:
            expressao = input("\nDigite a expressão (ex: 5 + 3): ").strip()
            
            if expressao.lower() == 'sair':
                break
            
            # Avaliar a expressão matemática
            resultado = eval(expressao)
            print(f"Resultado: {resultado}")
            
        except ZeroDivisionError:
            print("Erro: Divisão por zero!")
        except SyntaxError:
            print("Erro: Expressão inválida!")
        except Exception as e:
            print(f"Erro: {e}")

if __name__ == "__main__":
    print("Escolha o modo:")
    print("1. Calculadora com menu")
    print("2. Calculadora rápida")
    
    modo = input("Digite 1 ou 2: ").strip()
    
    if modo == '1':
        calculadora()
    elif modo == '2':
        calculadora_rapida()
    else:
        print("Modo inválido. Executando calculadora com menu...")
        calculadora()
