# Display CSV - FIAP DEMO Project

> **⚠️ DEMO PROJECT** | This is a demonstration project created for FIAP educational purposes only.

---

## 🇧🇷 Português

### Sobre o Projeto

**Display CSV** é um projeto DEMO desenvolvido pela **FIAP** (Faculdade de Informática e Administração Paulista) como exemplo prático de desenvolvimento web com Python e Flask.

### Funcionalidades

- ✅ Upload de arquivo CSV via formulário web
- ✅ Leitura de CSV com tratamento de múltiplas codificações (UTF-8, latin1, ISO-8859-1)
- ✅ Exibição dos dados em tabela HTML formatada
- ✅ Interface simples e responsiva

### Tecnologias Utilizadas

- **Python 3.x**
- **Flask** - Framework web
- **Pandas** - Processamento de dados
- **HTML/CSS** - Interface frontend

### Estrutura do Projeto

```
displaycsv/
├── app.py                 # Aplicação principal Flask
├── templates/
│   ├── index.html        # Página de upload
│   └── display.html      # Página de exibição de dados
└── README.md             # Este arquivo
```

### Como Executar

1. **Instalar dependências:**
   ```bash
   pip install flask pandas
   ```

2. **Executar a aplicação:**
   ```bash
   python app.py
   ```

3. **Acessar no navegador:**
   ```
   http://localhost:5000
   ```

4. **Fazer upload de um arquivo CSV** e visualizar os dados formatados em tabela.

### Notas Importantes

- Arquivo deve estar no formato CSV com delimitador `;` (ponto-e-vírgula)
- A aplicação tenta ler com múltiplas codificações para melhor compatibilidade
- Modo debug ativado - mudar em produção!

---

## 🇬🇧 English

### About the Project

**Display CSV** is a DEMO project developed by **FIAP** (Faculdade de Informática e Administração Paulista) as a practical example of web development with Python and Flask.

### Features

- ✅ CSV file upload through web form
- ✅ CSV reading with handling of multiple encodings (UTF-8, latin1, ISO-8859-1)
- ✅ Display data in a formatted HTML table
- ✅ Simple and responsive interface

### Technologies Used

- **Python 3.x**
- **Flask** - Web framework
- **Pandas** - Data processing
- **HTML/CSS** - Frontend interface

### Project Structure

```
displaycsv/
├── app.py                 # Main Flask application
├── templates/
│   ├── index.html        # Upload page
│   └── display.html      # Data display page
└── README.md             # This file
```

### How to Run

1. **Install dependencies:**
   ```bash
   pip install flask pandas
   ```

2. **Run the application:**
   ```bash
   python app.py
   ```

3. **Access in your browser:**
   ```
   http://localhost:5000
   ```

4. **Upload a CSV file** and view the data formatted in a table.

### Important Notes

- File must be in CSV format with `;` (semicolon) delimiter
- The application attempts to read with multiple encodings for better compatibility
- Debug mode is enabled - change for production!

---

**Developed by:** FIAP  
**Project Type:** Educational Demo  
**Last Updated:** March 2026
