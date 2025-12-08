# 🧩 Estudo Dirigido 08 – API Django REST

Este projeto foi desenvolvido como atividade do **Estudo Dirigido 08**, utilizando **Python + Django REST Framework** para criar uma API de inventário de bens com CRUD, painel administrativo e documentação Swagger.

---

## 🚀 Tecnologias Utilizadas

- Python 3.12+
- Django 5.x
- Django REST Framework (DRF)
- DRF Spectacular (Swagger)
- SQLite3 (banco de dados)

---

## 📁 Estrutura do Projeto


A aplicação principal está no diretório `core`, contendo os modelos, views, serializers, URLs e configuração do Admin.

---

## 🗄️ Modelos Implementados

### ✅ Unidade  
Contém:  
- id  
- nome  
- endereço (campo opcional)

### ✅ Sala  
Contém:  
- id  
- nome  
- unidade (FK para Unidade)

### ✅ Status  
Contém:  
- id  
- nome  
- descrição

### ✅ Bem  
Contém:  
- id  
- nome  
- tombo (código único)
- unidade (FK)
- sala (FK)
- status (FK)
- timestamps

---

## 🔗 Endpoints da API

### Listagem / Criação


### Detalhes / Atualização / Exclusão

---

## 🧾 Documentação Swagger

A documentação automática da API está disponível em:


---

## 🔧 Como Rodar o Projeto

### 1️⃣ Ativar o ambiente virtual
