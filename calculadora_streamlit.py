import streamlit as st
import re
from calculadora import calculadora, calculadora_rapida

# Configuração da página
st.set_page_config(
    page_title="Calculadora Profissional",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado para uma interface mais profissional
st.markdown("""
<style>
    /* Reset e configurações gerais */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }
    
    /* Cabeçalho principal */
    .main-header {
        text-align: center;
        padding: 3rem 2rem;
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 50%, #667eea 100%);
        color: white;
        border-radius: 20px;
        margin-bottom: 3rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M 10 0 L 0 0 0 10" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="0.5"/></pattern></defs><rect width="100" height="100" fill="url(%23grid)"/></svg>');
        opacity: 0.3;
    }
    
    .main-header h1 {
        font-size: 3.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        position: relative;
        z-index: 1;
    }
    
    .main-header p {
        font-size: 1.2rem;
        margin: 1rem 0 0 0;
        opacity: 0.9;
        position: relative;
        z-index: 1;
    }
    
    /* Display da calculadora */
    .calculator-display {
        background: linear-gradient(145deg, #f0f2f6, #ffffff);
        border: 3px solid #e1e8ed;
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
        text-align: right;
        font-family: 'Courier New', monospace;
        box-shadow: 
            inset 0 2px 4px rgba(0,0,0,0.1),
            0 8px 25px rgba(0,0,0,0.15);
        position: relative;
        overflow: hidden;
    }
    
    .calculator-display::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #667eea, #764ba2, #667eea);
        background-size: 200% 100%;
        animation: shimmer 3s ease-in-out infinite;
    }
    
    @keyframes shimmer {
        0%, 100% { background-position: 200% 0; }
        50% { background-position: -200% 0; }
    }
    
    .operation-display {
        color: #6c757d;
        font-size: 1.1rem;
        margin-bottom: 0.8rem;
        font-weight: 500;
        opacity: 0.8;
    }
    
    .result-display {
        color: #2c3e50;
        font-size: 2.8rem;
        font-weight: 700;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
        word-break: break-all;
    }
    
    /* Botões da calculadora */
    .calc-button {
        width: 100%;
        height: 70px;
        font-size: 1.4rem;
        font-weight: 600;
        border-radius: 15px;
        border: none;
        margin: 3px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        position: relative;
        overflow: hidden;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .calc-button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }
    
    .calc-button:hover::before {
        left: 100%;
    }
    
    .calc-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }
    
    .calc-button:active {
        transform: translateY(0);
        box-shadow: 0 2px 10px rgba(0,0,0,0.2);
    }
    
    .number-button {
        background: linear-gradient(145deg, #ffffff, #f8f9fa);
        color: #2c3e50;
        border: 2px solid #e9ecef;
    }
    
    .number-button:hover {
        background: linear-gradient(145deg, #f8f9fa, #e9ecef);
        border-color: #dee2e6;
    }
    
    .operation-button {
        background: linear-gradient(145deg, #667eea, #764ba2);
        color: white;
        border: 2px solid #5a6fd8;
    }
    
    .operation-button:hover {
        background: linear-gradient(145deg, #5a6fd8, #6a4190);
        border-color: #4c63d2;
    }
    
    .equals-button {
        background: linear-gradient(145deg, #28a745, #20c997);
        color: white;
        border: 2px solid #1e7e34;
        font-size: 1.6rem;
    }
    
    .equals-button:hover {
        background: linear-gradient(145deg, #1e7e34, #17a2b8);
        border-color: #155724;
    }
    
    .clear-button {
        background: linear-gradient(145deg, #dc3545, #e74c3c);
        color: white;
        border: 2px solid #c82333;
    }
    
    .clear-button:hover {
        background: linear-gradient(145deg, #c82333, #d63031);
        border-color: #bd2130;
    }
    
    .special-button {
        background: linear-gradient(145deg, #ffc107, #ffb300);
        color: #212529;
        border: 2px solid #ffca2c;
    }
    
    .special-button:hover {
        background: linear-gradient(145deg, #ffb300, #ff8f00);
        border-color: #ffc107;
    }
    
    /* Container da calculadora */
    .calculator-container {
        background: linear-gradient(145deg, #f8f9fa, #ffffff);
        border-radius: 25px;
        padding: 2rem;
        box-shadow: 
            0 20px 40px rgba(0,0,0,0.1),
            inset 0 1px 0 rgba(255,255,255,0.8);
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    /* Histórico */
    .history-container {
        background: linear-gradient(145deg, #ffffff, #f8f9fa);
        border-radius: 20px;
        padding: 1.5rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        border: 1px solid #e9ecef;
    }
    
    .history-item {
        background: linear-gradient(145deg, #f8f9fa, #e9ecef);
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
        font-family: 'Courier New', monospace;
        font-size: 0.9rem;
    }
    
    .history-item:hover {
        background: linear-gradient(145deg, #e9ecef, #dee2e6);
        transform: translateX(5px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Input da calculadora rápida */
    .quick-calc-input {
        font-size: 1.3rem;
        padding: 1.5rem;
        border-radius: 15px;
        border: 3px solid #e9ecef;
        background: linear-gradient(145deg, #ffffff, #f8f9fa);
        font-family: 'Courier New', monospace;
        transition: all 0.3s ease;
    }
    
    .quick-calc-input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        outline: none;
    }
    
    /* Resultado da calculadora rápida */
    .result-box {
        background: linear-gradient(145deg, #d4edda, #c3e6cb);
        border: 3px solid #28a745;
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        box-shadow: 0 5px 15px rgba(40, 167, 69, 0.2);
    }
    
    .result-box .result-label {
        color: #155724;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .result-box .result-value {
        color: #0f5132;
        font-size: 2.2rem;
        font-weight: 700;
        font-family: 'Courier New', monospace;
    }
    
    /* Abas personalizadas */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
        background: linear-gradient(145deg, #f8f9fa, #e9ecef);
        border-radius: 15px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 1rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(145deg, #667eea, #764ba2);
        color: white;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
    }
    
    /* Botões do Streamlit personalizados */
    .stButton > button {
        border-radius: 15px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }
    
    /* Responsividade */
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 2.5rem;
        }
        
        .result-display {
            font-size: 2.2rem;
        }
        
        .calc-button {
            height: 60px;
            font-size: 1.2rem;
        }
    }
    
    /* Animações de entrada */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .calculator-container, .history-container {
        animation: fadeInUp 0.6s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# Inicializar estado da sessão
if 'calculator_state' not in st.session_state:
    st.session_state.calculator_state = {
        'display': '0',
        'previous_value': None,
        'operation': None,
        'waiting_for_operand': False
    }

if 'history' not in st.session_state:
    st.session_state.history = []

if 'quick_calc_input' not in st.session_state:
    st.session_state.quick_calc_input = ''

if 'quick_calc_result' not in st.session_state:
    st.session_state.quick_calc_result = ''

def input_digit(digit):
    """Adiciona dígito ao display"""
    state = st.session_state.calculator_state
    
    if state['waiting_for_operand']:
        st.session_state.calculator_state = {
            **state,
            'display': digit,
            'waiting_for_operand': False
        }
    else:
        st.session_state.calculator_state = {
            **state,
            'display': state['display'] if state['display'] != '0' else digit
        }

def input_decimal():
    """Adiciona ponto decimal"""
    state = st.session_state.calculator_state
    
    if state['waiting_for_operand']:
        st.session_state.calculator_state = {
            **state,
            'display': '0.',
            'waiting_for_operand': False
        }
    elif '.' not in state['display']:
        st.session_state.calculator_state = {
            **state,
            'display': state['display'] + '.'
        }

def clear_calculator():
    """Limpa a calculadora"""
    st.session_state.calculator_state = {
        'display': '0',
        'previous_value': None,
        'operation': None,
        'waiting_for_operand': False
    }

def perform_operation(next_operation):
    """Executa operação matemática"""
    state = st.session_state.calculator_state
    input_value = float(state['display'])
    
    if state['previous_value'] is None:
        st.session_state.calculator_state = {
            **state,
            'previous_value': input_value,
            'operation': next_operation,
            'waiting_for_operand': True
        }
    elif state['operation']:
        current_value = state['previous_value']
        new_value = current_value
        
        if state['operation'] == '+':
            new_value = current_value + input_value
        elif state['operation'] == '-':
            new_value = current_value - input_value
        elif state['operation'] == '×':
            new_value = current_value * input_value
        elif state['operation'] == '÷':
            if input_value == 0:
                st.error("Erro: Divisão por zero!")
                return
            new_value = current_value / input_value
        
        # Adicionar ao histórico
        history_entry = f"{current_value} {state['operation']} {input_value} = {new_value}"
        st.session_state.history.insert(0, history_entry)
        if len(st.session_state.history) > 10:
            st.session_state.history = st.session_state.history[:10]
        
        st.session_state.calculator_state = {
            'display': str(new_value),
            'previous_value': new_value,
            'operation': next_operation,
            'waiting_for_operand': True
        }

def calculate_quick_expression():
    """Calcula expressão rápida"""
    try:
        # Substituir símbolos para eval
        sanitized = st.session_state.quick_calc_input.replace('×', '*').replace('÷', '/')
        result = eval(sanitized)
        st.session_state.quick_calc_result = str(result)
        
        # Adicionar ao histórico
        history_entry = f"{st.session_state.quick_calc_input} = {result}"
        st.session_state.history.insert(0, history_entry)
        if len(st.session_state.history) > 10:
            st.session_state.history = st.session_state.history[:10]
            
    except Exception as e:
        st.session_state.quick_calc_result = f"Erro: {str(e)}"

def create_calculator_button(text, key, button_type="number", help_text=""):
    """Cria um botão da calculadora com estilo personalizado"""
    button_style = ""
    if button_type == "number":
        button_style = "number-button"
    elif button_type == "operation":
        button_style = "operation-button"
    elif button_type == "equals":
        button_style = "equals-button"
    elif button_type == "clear":
        button_style = "clear-button"
    elif button_type == "special":
        button_style = "special-button"
    
    return st.button(
        text, 
        key=key, 
        help=help_text,
        use_container_width=True
    )

def main():
    # Cabeçalho principal
    st.markdown("""
    <div class="main-header">
        <h1>🧮 Calculadora Profissional</h1>
        <p>Interface moderna e intuitiva para cálculos precisos</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Criar abas
    tab1, tab2 = st.tabs(["🧮 Calculadora Visual", "⚡ Calculadora Rápida"])
    
    with tab1:
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown('<div class="calculator-container">', unsafe_allow_html=True)
            st.markdown("### 🧮 Calculadora Principal")
            
            # Display da calculadora
            state = st.session_state.calculator_state
            
            display_html = f"""
            <div class="calculator-display">
                <div>
                    {f'<div class="operation-display">{state["previous_value"]} {state["operation"]}</div>' if state["operation"] and state["previous_value"] is not None else ''}
                    <div class="result-display">{state["display"]}</div>
                </div>
            </div>
            """
            st.markdown(display_html, unsafe_allow_html=True)
            
            # Grid de botões da calculadora
            st.markdown("#### Controles")
            
            # Linha 1: Limpar, +/-, %, ÷
            col1_1, col1_2, col1_3, col1_4 = st.columns(4)
            with col1_1:
                if create_calculator_button("C", "clear", "clear", "Limpar tudo"):
                    clear_calculator()
                    st.rerun()
            with col1_2:
                if create_calculator_button("±", "sign", "special", "Trocar sinal"):
                    if state['display'] != '0':
                        st.session_state.calculator_state = {
                            **state,
                            'display': str(-float(state['display']))
                        }
                        st.rerun()
            with col1_3:
                if create_calculator_button("%", "percent", "special", "Porcentagem"):
                    st.session_state.calculator_state = {
                        **state,
                        'display': str(float(state['display']) / 100)
                    }
                    st.rerun()
            with col1_4:
                if create_calculator_button("÷", "divide", "operation", "Divisão"):
                    perform_operation('÷')
                    st.rerun()
            
            # Linha 2: 7, 8, 9, ×
            col2_1, col2_2, col2_3, col2_4 = st.columns(4)
            with col2_1:
                if create_calculator_button("7", "seven", "number"):
                    input_digit('7')
                    st.rerun()
            with col2_2:
                if create_calculator_button("8", "eight", "number"):
                    input_digit('8')
                    st.rerun()
            with col2_3:
                if create_calculator_button("9", "nine", "number"):
                    input_digit('9')
                    st.rerun()
            with col2_4:
                if create_calculator_button("×", "multiply", "operation", "Multiplicação"):
                    perform_operation('×')
                    st.rerun()
            
            # Linha 3: 4, 5, 6, -
            col3_1, col3_2, col3_3, col3_4 = st.columns(4)
            with col3_1:
                if create_calculator_button("4", "four", "number"):
                    input_digit('4')
                    st.rerun()
            with col3_2:
                if create_calculator_button("5", "five", "number"):
                    input_digit('5')
                    st.rerun()
            with col3_3:
                if create_calculator_button("6", "six", "number"):
                    input_digit('6')
                    st.rerun()
            with col3_4:
                if create_calculator_button("-", "subtract", "operation", "Subtração"):
                    perform_operation('-')
                    st.rerun()
            
            # Linha 4: 1, 2, 3, +
            col4_1, col4_2, col4_3, col4_4 = st.columns(4)
            with col4_1:
                if create_calculator_button("1", "one", "number"):
                    input_digit('1')
                    st.rerun()
            with col4_2:
                if create_calculator_button("2", "two", "number"):
                    input_digit('2')
                    st.rerun()
            with col4_3:
                if create_calculator_button("3", "three", "number"):
                    input_digit('3')
                    st.rerun()
            with col4_4:
                if create_calculator_button("+", "add", "operation", "Adição"):
                    perform_operation('+')
                    st.rerun()
            
            # Linha 5: 0, ., ⌫, =
            col5_1, col5_2, col5_3, col5_4 = st.columns([2, 1, 1, 1])
            with col5_1:
                if create_calculator_button("0", "zero", "number"):
                    input_digit('0')
                    st.rerun()
            with col5_2:
                if create_calculator_button(".", "decimal", "number", "Ponto decimal"):
                    input_decimal()
                    st.rerun()
            with col5_3:
                if create_calculator_button("⌫", "backspace", "special", "Apagar"):
                    if len(state['display']) > 1:
                        st.session_state.calculator_state = {
                            **state,
                            'display': state['display'][:-1]
                        }
                    else:
                        st.session_state.calculator_state = {
                            **state,
                            'display': '0'
                        }
                    st.rerun()
            with col5_4:
                if create_calculator_button("=", "equals", "equals", "Calcular"):
                    perform_operation('=')
                    st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="history-container">', unsafe_allow_html=True)
            st.markdown("### 📊 Histórico")
            
            if st.button("🗑️ Limpar", key="clear_history", help="Limpar histórico"):
                st.session_state.history = []
                st.rerun()
            
            if st.session_state.history:
                for i, entry in enumerate(st.session_state.history):
                    if st.button(entry, key=f"history_{i}", help="Clique para usar este resultado"):
                        # Extrair resultado do histórico
                        result = entry.split('=')[-1].strip()
                        st.session_state.calculator_state = {
                            **st.session_state.calculator_state,
                            'display': result,
                            'waiting_for_operand': False
                        }
                        st.rerun()
            else:
                st.info("📝 Nenhum cálculo ainda")
                st.markdown("""
                <div style="text-align: center; padding: 2rem; color: #6c757d;">
                    <div style="font-size: 3rem; margin-bottom: 1rem;">📊</div>
                    <p>Seus cálculos aparecerão aqui</p>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
    
    with tab2:
        st.markdown("### ⚡ Calculadora Rápida")
        st.markdown("Digite uma expressão matemática e pressione Enter ou use os botões abaixo")
        
        # Input para expressão
        expression = st.text_input(
            "Expressão:",
            value=st.session_state.quick_calc_input,
            placeholder="Ex: 25 + 75 × 2",
            key="quick_input",
            help="Use +, -, ×, ÷, (), ** para potência"
        )
        
        st.session_state.quick_calc_input = expression
        
        # Botões para expressão rápida organizados em grid
        st.markdown("#### Teclado Virtual")
        
        # Linha 1: 7, 8, 9, ÷, C
        col_q1, col_q2, col_q3, col_q4, col_q5 = st.columns(5)
        with col_q1:
            if st.button("7", key="q7", help="Número 7"):
                st.session_state.quick_calc_input += "7"
                st.rerun()
        with col_q2:
            if st.button("8", key="q8", help="Número 8"):
                st.session_state.quick_calc_input += "8"
                st.rerun()
        with col_q3:
            if st.button("9", key="q9", help="Número 9"):
                st.session_state.quick_calc_input += "9"
                st.rerun()
        with col_q4:
            if st.button("÷", key="qdivide", help="Divisão"):
                st.session_state.quick_calc_input += " ÷ "
                st.rerun()
        with col_q5:
            if st.button("C", key="qclear", help="Limpar"):
                st.session_state.quick_calc_input = ""
                st.session_state.quick_calc_result = ""
                st.rerun()
        
        # Linha 2: 4, 5, 6, ×, (
        col_q6, col_q7, col_q8, col_q9, col_q10 = st.columns(5)
        with col_q6:
            if st.button("4", key="q4", help="Número 4"):
                st.session_state.quick_calc_input += "4"
                st.rerun()
        with col_q7:
            if st.button("5", key="q5", help="Número 5"):
                st.session_state.quick_calc_input += "5"
                st.rerun()
        with col_q8:
            if st.button("6", key="q6", help="Número 6"):
                st.session_state.quick_calc_input += "6"
                st.rerun()
        with col_q9:
            if st.button("×", key="qmultiply", help="Multiplicação"):
                st.session_state.quick_calc_input += " × "
                st.rerun()
        with col_q10:
            if st.button("(", key="qlparen", help="Parêntese esquerdo"):
                st.session_state.quick_calc_input += "("
                st.rerun()
        
        # Linha 3: 1, 2, 3, -, )
        col_q11, col_q12, col_q13, col_q14, col_q15 = st.columns(5)
        with col_q11:
            if st.button("1", key="q1", help="Número 1"):
                st.session_state.quick_calc_input += "1"
                st.rerun()
        with col_q12:
            if st.button("2", key="q2", help="Número 2"):
                st.session_state.quick_calc_input += "2"
                st.rerun()
        with col_q13:
            if st.button("3", key="q3", help="Número 3"):
                st.session_state.quick_calc_input += "3"
                st.rerun()
        with col_q14:
            if st.button("-", key="qsubtract", help="Subtração"):
                st.session_state.quick_calc_input += " - "
                st.rerun()
        with col_q15:
            if st.button(")", key="qrparen", help="Parêntese direito"):
                st.session_state.quick_calc_input += ")"
                st.rerun()
        
        # Linha 4: 0, ., +, **, =
        col_q16, col_q17, col_q18, col_q19, col_q20 = st.columns(5)
        with col_q16:
            if st.button("0", key="q0", help="Número 0"):
                st.session_state.quick_calc_input += "0"
                st.rerun()
        with col_q17:
            if st.button(".", key="qdecimal", help="Ponto decimal"):
                st.session_state.quick_calc_input += "."
                st.rerun()
        with col_q18:
            if st.button("+", key="qadd", help="Adição"):
                st.session_state.quick_calc_input += " + "
                st.rerun()
        with col_q19:
            if st.button("**", key="qpower", help="Potência"):
                st.session_state.quick_calc_input += "**"
                st.rerun()
        with col_q20:
            if st.button("=", key="qequals", help="Calcular", type="primary"):
                calculate_quick_expression()
                st.rerun()
        
        # Botão calcular principal
        if st.button("🧮 Calcular Expressão", key="calculate_quick", type="primary", use_container_width=True):
            calculate_quick_expression()
            st.rerun()
        
        # Mostrar resultado
        if st.session_state.quick_calc_result:
            st.markdown(f"""
            <div class="result-box">
                <div class="result-label">Resultado</div>
                <div class="result-value">{st.session_state.quick_calc_result}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Rodapé com dicas
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #6c757d; padding: 2rem; background: linear-gradient(145deg, #f8f9fa, #ffffff); border-radius: 15px; margin-top: 2rem;">
        <h4 style="color: #495057; margin-bottom: 1rem;">💡 Dicas de Uso</h4>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem; text-align: left;">
            <div>
                <strong>📊 Histórico:</strong> Clique nos resultados para reutilizá-los
            </div>
            <div>
                <strong>⚡ Expressões:</strong> Suporte a parênteses e operações complexas
            </div>
            <div>
                <strong>🎯 Precisão:</strong> Cálculos com precisão decimal completa
            </div>
            <div>
                <strong>🔄 Navegação:</strong> Use as abas para alternar entre modos
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
