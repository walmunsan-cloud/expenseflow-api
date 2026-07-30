# Análise de Riscos — ExpenseFlow API

## 1. Contexto do projeto

O ExpenseFlow API é uma API REST desenvolvida em Python utilizando FastAPI, SQLAlchemy e SQLite para gerenciamento de despesas.

O projeto contempla modelos de dados, schemas de validação, operações CRUD e conexão com banco de dados.

A análise de riscos considera a evolução da aplicação e possíveis cenários de utilização em ambiente produtivo, principalmente em relação à segurança, integridade dos dados, escalabilidade e manutenção.

## 2. Principais riscos identificados

### R01 — Ausência de autenticação e controle de acesso

**Descrição:**  
A API ainda não possui uma camada completa de autenticação e autorização de usuários.

**Probabilidade:** Alta

**Impacto:** Alto

**Nível de risco:** Crítico

**Impacto no projeto:**  
Em um ambiente produtivo, usuários não autorizados poderiam acessar ou alterar informações relacionadas às despesas.

**Estratégia de resposta:** Mitigar.

**Ações propostas:**
- Implementar autenticação de usuários;
- Utilizar JWT ou OAuth2;
- Controlar permissões de acesso aos endpoints;
- Proteger operações de criação, alteração e exclusão;
- Armazenar credenciais de forma segura;
- Criar testes para os mecanismos de segurança.

---

### R02 — Limitações do SQLite

**Descrição:**  
O SQLite atende ao estágio atual do projeto, porém pode apresentar limitações com o crescimento da aplicação e aumento do volume de usuários e transações.

**Probabilidade:** Média

**Impacto:** Médio

**Nível de risco:** Moderado

**Impacto no projeto:**  
O crescimento da aplicação pode exigir maior capacidade de concorrência, disponibilidade e escalabilidade do banco de dados.

**Estratégia de resposta:** Mitigar.

**Ações propostas:**
- Monitorar o crescimento do volume de dados;
- Avaliar a utilização de um banco de dados mais adequado para produção;
- Considerar PostgreSQL ou outro SGBD relacional quando necessário;
- Planejar a migração antes que a limitação afete o sistema.

---

### R03 — Validação insuficiente de dados financeiros

**Descrição:**  
Entradas inválidas ou regras de negócio incompletas podem comprometer a consistência dos registros de despesas.

**Probabilidade:** Média

**Impacto:** Alto

**Nível de risco:** Alto

**Impacto no projeto:**  
Dados incorretos podem gerar inconsistências e comprometer a confiabilidade das informações armazenadas.

**Estratégia de resposta:** Mitigar.

**Ações propostas:**
- Ampliar as validações dos dados recebidos pela API;
- Utilizar schemas para validação das entradas;
- Definir regras claras para valores e campos obrigatórios;
- Criar testes para entradas válidas e inválidas.

---

### R04 — Cobertura insuficiente de testes automatizados

**Descrição:**  
A ausência de uma cobertura ampla de testes pode permitir que alterações futuras provoquem regressões nas funcionalidades existentes.

**Probabilidade:** Média

**Impacto:** Médio

**Nível de risco:** Moderado

**Impacto no projeto:**  
Mudanças no código podem introduzir erros que não sejam identificados antes da utilização da aplicação.

**Estratégia de resposta:** Mitigar.

**Ações propostas:**
- Ampliar a cobertura de testes;
- Criar testes para os principais endpoints;
- Testar cenários de erro;
- Executar testes antes das alterações e entregas;
- Considerar integração dos testes ao processo de CI/CD.

## 3. Priorização

O risco considerado prioritário é o **R01 — Ausência de autenticação e controle de acesso**, devido ao impacto potencial sobre informações financeiras.

A segurança deve ser tratada antes da utilização da API em um ambiente produtivo.

## 4. Conclusão

A análise demonstra que o ExpenseFlow API possui uma estrutura adequada para seu estágio atual, porém alguns riscos precisam ser tratados antes de uma utilização em produção.

A implementação de autenticação e autorização é considerada a ação de maior prioridade. Os demais riscos devem ser acompanhados durante a evolução do projeto, principalmente relacionados à validação de dados, testes e escalabilidade do banco de dados.