#!/usr/bin/env python3
"""
Script de teste para a calculadora Streamlit
"""

import sys
import os

def test_imports():
    """Testa se todos os imports necessários funcionam"""
    try:
        import streamlit as st
        print("✅ Streamlit importado com sucesso")
        print(f"   Versão: {st.__version__}")
    except ImportError as e:
        print(f"❌ Erro ao importar Streamlit: {e}")
        return False
    
    try:
        # Testar se o arquivo da calculadora existe
        if os.path.exists('calculadora_streamlit.py'):
            print("✅ Arquivo calculadora_streamlit.py encontrado")
        else:
            print("❌ Arquivo calculadora_streamlit.py não encontrado")
            return False
            
        if os.path.exists('calculadora.py'):
            print("✅ Arquivo calculadora.py encontrado")
        else:
            print("❌ Arquivo calculadora.py não encontrado")
            return False
            
    except Exception as e:
        print(f"❌ Erro ao verificar arquivos: {e}")
        return False
    
    return True

def test_calculadora_functions():
    """Testa as funções da calculadora original"""
    try:
        from calculadora import calculadora, calculadora_rapida
        print("✅ Funções da calculadora original importadas com sucesso")
        return True
    except ImportError as e:
        print(f"❌ Erro ao importar funções da calculadora: {e}")
        return False

def main():
    """Função principal de teste"""
    print("🧮 Testando Calculadora Streamlit")
    print("=" * 40)
    
    print("\n📁 Verificando diretório atual:")
    print(f"   Diretório: {os.getcwd()}")
    print(f"   Arquivos: {os.listdir('.')}")
    
    print("\n🔍 Testando imports:")
    if not test_imports():
        print("\n❌ Teste de imports falhou")
        return False
    
    print("\n🧮 Testando funções da calculadora:")
    if not test_calculadora_functions():
        print("\n❌ Teste de funções falhou")
        return False
    
    print("\n✅ Todos os testes passaram!")
    print("\n🚀 Para executar a aplicação, use:")
    print("   streamlit run calculadora_streamlit.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
