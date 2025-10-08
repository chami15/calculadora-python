# Calculadora Python

Uma calculadora simples desenvolvida em Python com interface de linha de comando que realiza operações matemáticas básicas.

## 🚀 Funcionalidades

- **Adição** (+)
- **Subtração** (-)
- **Multiplicação** (*)
- **Divisão** (/)
- **Potenciação** (**)
- **Módulo** (%)

## 📋 Modos de Operação

### 1. Calculadora com Menu
Interface interativa com menu de opções numeradas para cada operação.

### 2. Calculadora Rápida
Permite inserir expressões matemáticas diretamente (ex: `5 + 3 * 2`).

## 🛠️ Como Usar

### Pré-requisitos
- Python 3.x instalado no seu sistema

### Execução
1. Clone ou baixe este repositório
2. Navegue até o diretório do projeto
3. Execute o arquivo Python:

```bash
python calculadora.py
```

### Exemplo de Uso

```
Escolha o modo:
1. Calculadora com menu
2. Calculadora rápida

Digite 1 ou 2: 1

        CALCULADORA SIMPLES
========================================

Operações disponíveis:
1. Adição (+)
2. Subtração (-)
3. Multiplicação (*)
4. Divisão (/)
5. Potenciação (**)
6. Módulo (%)
7. Sair

Escolha uma operação (1-7): 1
Digite o primeiro número: 10
Digite o segundo número: 5

Resultado da adição:
10 + 5 = 15
```

## 🔧 Características Técnicas

- **Tratamento de Erros**: Validação de entrada e tratamento de divisão por zero
- **Interface Amigável**: Menu claro e mensagens informativas
- **Flexibilidade**: Dois modos de operação para diferentes necessidades
- **Robustez**: Tratamento de exceções para entrada inválida

## 📝 Estrutura do Código

- `calculadora()`: Função principal com menu interativo
- `calculadora_rapida()`: Função para cálculos rápidos via expressões
- Tratamento de exceções para `ValueError`, `ZeroDivisionError`, `KeyboardInterrupt`

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

---

**Desenvolvido com ❤️ em Python**
