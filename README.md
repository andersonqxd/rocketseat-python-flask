# 🛍️ E-commerce API - Flask + MVC

API RESTful desenvolvida com **Flask** seguindo o padrão **MVC (Model-View-Controller)**.  
Gerencie produtos com operações CRUD e aprenda na prática como estruturar um projeto limpo, modular e escalável. 🚀  

---

## 📂 Estrutura do Projeto

```bash
ecommerce/
│
├── app.py                      # Ponto de entrada da aplicação
│
├── config/
│   └── database.py             # Configuração do banco de dados (SQLAlchemy)
│
├── models/
│   └── product_model.py        # Model - Estrutura da tabela de produtos
│
├── controllers/
│   └── product_controller.py   # Controller - Lógica de negócio dos produtos
│
└── routes/
    └── product_routes.py       # View - Rotas com Blueprints
```

---

## ⚙️ Tecnologias Utilizadas

| Tecnologia | Descrição |
|-------------|------------|
| **Python 3.10+** | Linguagem principal |
| **Flask** | Framework web |
| **SQLAlchemy** | ORM para gerenciar o banco de dados |
| **SQLite** | Banco de dados local |
| **Blueprints** | Modularização de rotas |

---

## 🚀 Como Rodar o Projeto

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/andersonqxd/rocketseat-python-flask
cd ecommerce-flask
```

### 2️⃣ Criar e ativar o ambiente virtual
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
# ou
.venv\Scripts\activate    # Windows
```

### 3️⃣ Instalar as dependências
```bash
pip install -r requirements.txt
```

### 4️⃣ Executar o servidor
```bash
python app.py
```
O servidor iniciará em:
```
http://127.0.0.1:5000
```

---

## 🔗 Endpoints Principais

| Método | Endpoint | Descrição |
|---------|-----------|------------|
| **POST** | `/api/products/add` | Adiciona um novo produto |
| **DELETE** | `/api/products/delete/<id>` | Deleta um produto existente |
| **GET** | `/` | Página inicial (“Hello, Flask MVC!”) |

---

## 🧱 Estrutura do Banco de Dados

**Tabela:** `products`

| Campo | Tipo | Descrição |
|--------|------|-----------|
| `id` | Integer (PK) | Identificador único |
| `name` | String(100) | Nome do produto |
| `price` | Float | Preço do produto |
| `description` | Text | Descrição opcional |

---

## 🧰 Modo Debug

Ativar o modo debug do Flask:
```bash
export FLASK_ENV=development
flask run
```

Ou diretamente no código:
```python
app.run(debug=True)
```

---

## 💡 Próximos Passos

- [ ] Implementar `GET /api/products` para listar produtos  
- [ ] Implementar `PUT /api/products/update/<id>` para atualizar produtos  
- [ ] Adicionar autenticação com JWT  
- [ ] Conectar com banco de dados PostgreSQL ou MySQL  

---

## 👨‍💻 Autor

**Anderson "Wesker"**  
Estudante de TI e entusiasta de back-end.  
💬 *“Aprender é iterar até o bug virar feature.”*  

---

## 📜 Licença

Licenciado sob a [MIT License](LICENSE).  
Sinta-se livre para usar, modificar e contribuir. 😎  