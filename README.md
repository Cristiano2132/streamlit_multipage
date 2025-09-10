# Streamlit Multipage Template

Este projeto é um **exemplo de aplicação multipágina com Streamlit**, estruturado segundo boas práticas de organização de código, separando interface, lógica, componentes reutilizáveis e testes.

---

## 📂 Estrutura de pastas

```
streamlit_app/
├── app.py                  # Ponto de entrada principal
├── pages/                  # Páginas adicionais (cada arquivo vira uma página)
│   ├── 1_home.py
│   └── 2_about.py
├── src/
│   ├── components/         # Componentes de UI reutilizáveis
│   │   └── header.py
│   ├── calculations/       # Funções de lógica e processamento
│   │   └── example.py
│   └── state.py            # Gerenciamento de estado (session_state)
├── tests/                  # Testes automatizados
│   └── test_example.py
├── assets/                 # Arquivos estáticos (imagens, CSS, logos)
│   └── README.txt
├── data/                   # Dados de entrada (se necessário)
├── output/                 # Resultados gerados (se necessário)
├── requirements.txt        # Dependências do projeto
├── README.md               # Este guia
└── .gitignore              # Arquivos a serem ignorados no Git
```

---

## 📜 Explicação dos componentes

### **app.py**
Arquivo principal do app.  
- Define configurações gerais (`st.set_page_config`).  
- Inicializa o estado da sessão (`init_state`).  
- Renderiza o cabeçalho lateral (`render_header`).  
- Exibe o conteúdo inicial da aplicação.  

---

### **pages/**
Cada arquivo dentro de `pages/` vira uma página automática no menu lateral do Streamlit.  

- **`1_home.py`**: página inicial, mostra uma tabela gerada em `src/calculations/example.py`.  
- **`2_about.py`**: página “Sobre”, com descrição da aplicação.  

---

### **src/components/**
Contém **componentes reutilizáveis de interface**.  

- **`header.py`**: define o cabeçalho lateral (`sidebar`) usado em todas as páginas.  

---

### **src/state.py**
Centraliza o gerenciamento de estado usando `st.session_state`.  
- Neste exemplo, inicializa uma variável `counter`.  
- Facilita controlar valores compartilhados entre páginas.  

---

### **src/calculations/**
Contém funções de **processamento e cálculos**.  

- **`example.py`**: retorna um `DataFrame` simples para exibição.  
- Aqui você colocaria toda a lógica de negócio da aplicação.  

---

### **tests/**
Contém testes automatizados (usando **pytest**).  

- **`test_example.py`**: garante que a função `get_sample_df` retorna os dados esperados.  

---

### **assets/**
Pasta para arquivos estáticos como imagens, CSS ou logos.  

- **`README.txt`**: lembrete para guardar assets aqui.  

---

### **requirements.txt**
Lista de dependências necessárias:  

```
streamlit
pandas
pytest
```

---

### **README.md**
Este arquivo com instruções completas.  

---

### **.gitignore**
Ignora arquivos e pastas que não devem ir para o Git, como:  

```
__pycache__/
.venv/
.env
.ipynb_checkpoints/
*.pyc
.pytest_cache/
.DS_Store
```

---

## 🚀 Como rodar o projeto

1. **Criar e ativar o ambiente virtual**

```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scriptsctivate      # Windows
```

2. **Instalar dependências**

```bash
pip install -r requirements.txt
```

3. **Rodar a aplicação**

```bash
streamlit run app.py
```

4. **Executar os testes**

```bash
pytest
```

---

## 🧩 Extensões possíveis

- Adicionar mais páginas em `pages/` (seguindo o padrão `X_nome.py`).  
- Criar novos componentes em `src/components/` para reutilizar em várias páginas.  
- Organizar cálculos e lógica de negócio em `src/calculations/`.  
- Usar `session_state` em `src/state.py` para persistir valores entre páginas.  
- Salvar dados em `data/` e gerar resultados em `output/`.  

---

## 📖 Referência
- [Documentação oficial Streamlit Multipage Apps](https://docs.streamlit.io/get-started/tutorials/create-a-multipage-app)
