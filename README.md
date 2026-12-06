# Sistema-de-Gestao-de-biblioteca-escolar


**Projeto Integrador — Grupo 17**  
**Disciplina:** Desenvolvimento de sistemas orientado a dispositivos móveis e baseados na web  
**Etapa Atual:** Etapa 1 — Planejamento do Projeto

---

## 📌 1. Problema e Contexto
Em muitas bibliotecas escolares, o controle do acervo e dos empréstimos ainda depende de planilhas soltas ou anotações manuais em papel. Esse cenário dificulta saber quais obras estão realmente disponíveis, identificar quem está com cada exemplar e acompanhar os prazos de devolução.

### Público-Alvo
* **Equipe da biblioteca e coordenação escolar:** gestão do acervo, cadastro de livros e controle de empréstimos e devoluções.
* **Alunos e professores:** consulta rápida de disponibilidade de exemplares por meio de smartphones, tablets ou computadores.

---

## 🎯 2. Objetivo da Aplicação
Desenvolver uma aplicação web responsiva integrada a um serviço web REST e a um banco de dados relacional, permitindo o cadastro do acervo de livros e o registro, consulta e atualização do status de empréstimos e devoluções na biblioteca escolar.

---

## ⚙️ 3. Requisitos Funcionais
* **RF01 — Cadastrar Livro:** Registrar uma nova obra no acervo (título, autor, código/ISBN, categoria e quantidade disponível).
* **RF02 — Listar Acervo:** Exibir a lista de livros cadastrados com indicação clara de disponibilidade.
* **RF03 — Consultar Detalhes:** Visualizar informações completas de um livro específico e seus empréstimos ativos.
* **RF04 — Registrar Empréstimo:** Vincular um livro a um usuário da escola definindo a data prevista de devolução.
* **RF05 — Atualizar Situação:** Alterar o status do empréstimo ou do livro (*emprestado*, *devolvido*, *atrasado* ou *disponível*).

---

## 🛠️ 4. Tecnologias Selecionadas
* **Front-end Responsivo:** HTML5, CSS3 e JavaScript (adaptação a smartphones, tablets e desktops).
* **Serviço Web REST:** Node.js com Express (ou Python com Flask/FastAPI) para processar requisições HTTP e aplicar regras de negócio.
* **Banco de Dados:** PostgreSQL ou MySQL (ou SQLite para testes locais) para armazenar livros, usuários e empréstimos.
* **Controle de Versão:** Git e GitHub para histórico de código, colaboração e registro do planejamento.

---

## 🏗️ 5. Arquitetura Conceitual da Aplicação

```text
+-----------------------------------+

|     INTERFACE WEB RESPONSIVA      |
|      (HTML5, CSS3, JavaScript)    |
+-----------------------------------+
                  ↕
+-----------------------------------+

|         SERVIÇO WEB REST          |
| (Recebe requisições e regras)     |
+-----------------------------------+
                  ↕
+-----------------------------------+

|          BANCO DE DADOS           |
| (Armazena livros e empréstimos)   |
+-----------------------------------+
```

---

## 🌐 6. Operações Previstas para o Serviço REST

| Método HTTP | Rota de Exemplo | Operação | Finalidade |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/livros` | Listar livros | Consultar o acervo e a disponibilidade |
| `GET` | `/api/livros/1` | Consultar livro por ID | Visualizar detalhes de um livro específico |
| `POST` | `/api/livros` | Cadastrar livro | Adicionar um novo livro ao acervo |
| `POST` | `/api/emprestimos` | Registrar empréstimo | Criar um registro de empréstimo |
| `PUT` | `/api/emprestimos/1` | Atualizar empréstimo | Registrar devolução ou alterar status |
| `DELETE` | `/api/livros/1` | Excluir livro | Remover um registro (se previsto nos requisitos) |

---

## ☁️ 7. Justificativa para Uso de Computação em Nuvem
A adoção da computação em nuvem permite hospedar a interface web responsiva, o serviço REST e o banco de dados de forma centralizada e acessível pela internet. Isso facilita o acesso de alunos, professores e da equipe da biblioteca dentro e fora da escola, sem depender de um computador local específico. Além disso, oferece escalabilidade para picos de uso (como início de semestre e feiras literárias) e simplifica rotinas de backup e disponibilidade.

---

## 📁 8. Estrutura do Repositório

```text
projeto-integrador-biblioteca-escolar/
├── docs/          # Planejamento inicial e apresentação da Etapa 1 (PDF)
├── frontend/      # Interface web responsiva (Etapa 2)
├── backend/       # Serviço web REST (Etapa 2)
├── database/      # Scripts e modelagem do banco de dados (Etapa 2)
└── README.md      # Documentação geral do projeto
```

---

## 👥 9. Integrantes do Grupo 17 e Divisão de Tarefas

* **Integrante 1 — [ANDRE LUIZ REIS DOS SANTOS]:** Liderança, alinhamento, problema e objetivo.
* **Integrante 2 — [GABRIEL BURGER]:** Especificação e viabilidade dos requisitos funcionais (RF01 a RF05).
* **Integrante 3 — [GABRIELA RAMOS JOAQUIM]:** Arquitetura conceitual e fluxo entre camadas.
* **Integrante 4 — [OSVALDO ALMEIDA JUNIOR]:** Planejamento das rotas e métodos HTTP do serviço REST.
* **Integrante 5 — [PEDRO GABRIEL SOUZA TRINDADE]:** Definição da stack tecnológica e justificativa de nuvem.
* **Integrante 6 — [Nome Completo]:** Cronograma, organização do GitHub e consolidação do PDF.
* *(Integrantes 7 e 8 — [Nomes Completos, se houver]: Apoio em Requisitos/REST, Arquitetura e revisão final)*
Os comentários não foram importados porque este arquivo é protegido por senha ou não pode ser analisado.
Exibindo Sistema biblioteca.txt…
