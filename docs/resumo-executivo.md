# Resumo Executivo — ExpenseFlow API

## 1. Cenário utilizado

Foi utilizado um projeto próprio desenvolvido durante a disciplina: o **ExpenseFlow API**, uma API REST para gerenciamento de despesas.

A aplicação foi desenvolvida utilizando Python, FastAPI, SQLAlchemy e SQLite, contemplando modelos de dados, schemas de validação, operações CRUD e conexão com banco de dados.

A análise foi realizada considerando a evolução da aplicação e possíveis cenários de utilização em ambiente produtivo.

## 2. Principais riscos identificados

Os principais riscos identificados no projeto foram:

- **Ausência de autenticação e controle de acesso:** a API ainda não possui uma camada completa de autenticação e autorização, o que pode permitir acesso indevido às informações financeiras.
- **Limitações do SQLite:** o banco atende ao estágio atual do projeto, mas pode apresentar limitações com o aumento do número de usuários e do volume de transações.
- **Validação de dados financeiros:** entradas inválidas ou regras de negócio incompletas podem comprometer a consistência dos registros de despesas.
- **Cobertura insuficiente de testes automatizados:** alterações futuras podem gerar regressões caso não existam testes suficientes para validar as funcionalidades existentes.

## 3. Estratégia de resposta prioritária

A estratégia considerada mais importante foi a **mitigação do risco relacionado à segurança da aplicação**.

A principal ação proposta é implementar autenticação e autorização dos usuários utilizando mecanismos como JWT ou OAuth2.

Também são consideradas importantes:

- Controle de permissões de acesso aos endpoints;
- Proteção das operações de criação, alteração e exclusão de despesas;
- Armazenamento seguro de credenciais;
- Criação de testes relacionados à segurança.

Essa estratégia foi priorizada porque o sistema trabalha com informações financeiras e, em um ambiente produtivo, o acesso não autorizado poderia comprometer a confidencialidade e a integridade dos dados.

## 4. Apoio da Inteligência Artificial Generativa

A Inteligência Artificial Generativa foi utilizada como ferramenta de apoio durante a atividade.

A IA auxiliou principalmente na:

- Identificação e organização dos riscos técnicos;
- Análise dos possíveis impactos dos riscos;
- Definição de estratégias de resposta;
- Estruturação dos documentos de análise de riscos;
- Revisão e melhoria da clareza da documentação;
- Organização das informações para apresentação dos resultados.

A utilização da IA permitiu acelerar a elaboração dos artefatos e ampliar a análise de possíveis problemas do projeto.

## 5. Limitações e cuidados

Durante a utilização da Inteligência Artificial Generativa, foi necessário analisar criticamente as respostas produzidas.

Algumas sugestões podem ser genéricas ou não considerar completamente o contexto e o estágio atual do projeto. Por esse motivo, as recomendações foram avaliadas antes de serem incorporadas à documentação.

Os principais cuidados foram:

- Validar as recomendações considerando a arquitetura real da aplicação;
- Avaliar se as soluções sugeridas são adequadas ao estágio atual do projeto;
- Evitar a implementação de complexidades desnecessárias;
- Não considerar as sugestões da IA como decisões técnicas definitivas;
- Manter a validação e a decisão final sob responsabilidade do desenvolvedor.

## 6. Conclusão

A análise de riscos demonstrou que o ExpenseFlow API possui uma estrutura adequada para seu estágio atual, mas existem pontos que precisam ser tratados antes de uma utilização em ambiente produtivo.

O risco relacionado à autenticação e ao controle de acesso foi considerado prioritário devido à natureza financeira das informações manipuladas pela aplicação.

A Inteligência Artificial Generativa mostrou-se útil para acelerar a identificação dos riscos, estruturar as informações e apoiar a documentação. Entretanto, sua utilização deve estar associada à análise crítica e à validação humana.

Dessa forma, a IA foi utilizada como ferramenta de apoio ao processo de análise, e não como substituta da avaliação técnica do desenvolvedor.