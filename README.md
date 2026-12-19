# 🛡️ Senticyber

> O DIO Agent transformado num mentor de segurança, o **Senticyber**, a partir do [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent).

Este repositório é a minha entrega do desafio. Ele parte do DIO Agent, o mentor de estudos com IA da [DIO](https://dio.me), e acrescenta uma especialização em segurança de aplicações. É um projeto de estudo e não um produto oficial da DIO.

---

## 🎯 A especialização e o porquê

O DIO Agent original é um **mentor de estudos**: ajuda a planejar, destravar desafios e entender conceitos. Eu dei a ele uma segunda função: atuar como **Senticyber, um especialista em AppSec** (segurança de aplicações) que analisa vulnerabilidades.

O Senticyber segue dois princípios:

- **Contexto antes de agir.** Ele não sugere nada sem antes perguntar se o sistema é de produção ou de laboratório, o que está exposto e qual o impacto no negócio. A mesma falha pode ser crítica num sistema em produção e quase irrelevante num laboratório isolado.
- **Sempre foco em defesa.** Ele explica como uma falha funciona para que a pessoa saiba reconhecer, prevenir e corrigir. Nunca entrega exploit pronto nem comandos de ataque.

**Por quê:** segurança é uma área em que uma resposta genérica pode fazer mal. Um bom mentor de segurança precisa ensinar a pensar como um profissional: avaliar o risco, entender a causa e validar a correção. Também não pode virar um gerador de ataques. Ele continua com o jeito do DIO Agent: paciente, didático e encorajador.

---

## 🗂️ Arquivos criados ou alterados

**Criados**
- `skills/vulnerability-analysis/SKILL.md`: o roteiro de análise de vulnerabilidade que o agente segue.
- `skills/vulnerability-analysis/README.md`: explica a skill para pessoas: o que faz, quando é usada e o que não faz.
- `agent/knowledge/security-basics.md`: fundamentos de segurança. Vulnerabilidade, ameaça e risco (e a diferença entre eles), a tríade CIA e boas práticas: defesa em profundidade, menor privilégio, validação de entrada e OWASP Top 10.
- `lab/app_vulneravel.py` e `lab/app.py`: os arquivos do laboratório da demonstração.

**Alterados**
- `agent/persona.md`: ganhou a seção "Especialização: Senticyber, mentor de segurança".
- `AGENTS.md`: uma linha na tabela de Skills para `vulnerability-analysis` e uma linha na Base de conhecimento para `security-basics.md`.
- `README.md`: este arquivo, reescrito para a entrega.

---

## ▶️ Como rodar o agente

O agente roda no **Claude Code**, um harness (o programa onde o agente funciona).

1. Instale o Claude Code seguindo a [documentação oficial](https://code.claude.com/docs).
2. Baixe este repositório.
3. No terminal, entre na pasta do projeto e rode:

   ```bash
   claude
   ```

4. Converse normalmente. Por exemplo: *"Esse login tem alguma falha de segurança?"*

Ao abrir a pasta, o Claude Code lê sozinho o `CLAUDE.md`, que importa o `AGENTS.md`. O `AGENTS.md` define o agente, aponta para a persona e para a base de conhecimento e traz a tabela de skills. Quando a conversa combina com uma skill, o agente abre o `SKILL.md` dela e segue o processo. Você não precisa chamar nada pelo nome.

Como o projeto segue o padrão aberto `AGENTS.md`, ele também funciona em outros harnesses compatíveis, como mostra o [repositório oficial](https://github.com/digitalinnovationone/dio-agent).

---

## ✨ A melhoria que escolhi

A skill `vulnerability-analysis` faz **toda análise sair no mesmo formato**, em vez de cada resposta ter um jeito diferente:

1. **Contexto:** produção ou laboratório, exposição e impacto no negócio.
2. **A falha**, com o local exato.
3. **Impacto, probabilidade e severidade** (Baixa, Média, Alta ou Crítica).
4. **Mapeamento** de cada falha para as referências do mercado:
   - **CWE:** a fraqueza no código.
   - **MITRE ATT&CK:** a técnica que o atacante usa.
   - **OWASP Top 10:** a categoria de risco, em aplicações web.
5. **A contramedida:** a correção na causa raiz mais as camadas extras de defesa.
6. **A validação:** como confirmar que a falha foi fechada e quais riscos ainda ficam.

Com um formato fixo, as análises ficam fáceis de comparar, e o estudante aprende a ligar cada ataque à defesa correspondente.

---

## 🧪 Demonstração

**1. Login com SQL Injection (`lab/`)**
- `lab/app_vulneravel.py` é um login que monta a query SQL concatenando o que o usuário digita. Com o usuário `admin' --`, o login entra sem a senha.
- O agente analisou a falha e a mapeou para **CWE-89** (SQL Injection) e **MITRE ATT&CK T1190** (Exploit Public-Facing Application).
- Ele corrigiu o código em `lab/app.py` com **consulta parametrizada** e também passou a guardar as senhas como hash PBKDF2.
- Por fim, **revalidou**: testou de novo os mesmos tipos de ataque (comentário SQL, `OR '1'='1'`, `UNION`, `DROP TABLE`) e todos foram negados. O login legítimo continuou funcionando. Ele também apontou os riscos que sobraram, como a falta de limite de tentativas.

Os dois arquivos são só para laboratório e rodam na máquina local, com SQLite em memória:

```bash
python lab/app_vulneravel.py   # versão vulnerável
python lab/app.py              # versão corrigida
```

**2. Servidor Ubuntu exposto na internet**
Pedi ajuda para avaliar os riscos de um servidor de laboratório exposto. O agente não começou com uma receita genérica de proteção. Ele explicou por que um servidor exposto atrai ataques automáticos e perguntou primeiro quais serviços estavam acessíveis. Como ponto de partida, sugeriu só um comando de leitura (`sudo ss -tulpn`, que lista as portas abertas), para eu mesmo descobrir esse contexto.

---

## 📁 Estrutura do repositório

```
dio-agent/
├── README.md                    Este guia
├── AGENTS.md                    Definição do agente (lida pelo harness)
├── CLAUDE.md                    Atalho do Claude Code para o AGENTS.md
├── agent/
│   ├── persona.md               Personalidade do agente e a especialização Senticyber
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md   Fundamentos de segurança
├── skills/
│   ├── README.md                Como as skills funcionam
│   ├── vulnerability-analysis/  Skill de análise de vulnerabilidade (SKILL.md + README.md)
│   └── ...                      Skills originais do DIO Agent
├── lab/
│   ├── app_vulneravel.py        Login vulnerável a SQL Injection
│   └── app.py                   Login corrigido com consulta parametrizada
└── docs/                        Glossário e guias do DIO Agent original
```

---

## 🙏 Créditos

Feito a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da [DIO](https://dio.me). As skills originais (plano de estudos, destravar desafio, explicar conceito, pesquisa na web, revisão de portfólio e caminho AI Builder) continuam funcionando normalmente.
