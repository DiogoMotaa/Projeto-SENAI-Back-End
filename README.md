#  EcoWave API - Gamificação Ambiental

Sistema de monitoramento de limpeza de praias desenvolvido como projeto para o curso de Computação do SENAI. O sistema utiliza Python, Flask e MySQL para transformar a coleta de lixo em uma experiência gamificada.

##  Como Rodar o Projeto

1. **Configurar o Banco de Dados:**
   - Execute o script localizado em `docs/script_banco.sql` no seu terminal MySQL ou Workbench.

2. **Preparar o Ambiente Python:**
   - Ative o ambiente virtual: `.\venv\Scripts\Activate.ps1`
   - Instale as dependências: `pip install -r requirements.txt`

3. **Iniciar a API:**
   - Execute o comando: `python app.py`
   - A API estará disponível em `http://127.0.0.1:5000`

##  Tecnologias Utilizadas
- **Linguagem:** Python 3.x
- **Framework:** Flask
- **Banco de Dados:** MySQL 8.0
- **Documentação:** UML (Diagrama de Classes)

##  Regras de Gamificação
- O XP é calculado com base no peso do resíduo e na dificuldade da praia.
- **Fórmula:** `XP = peso * dificuldade * 10`