# Fundamentos de segurança

Conceitos base que o agente usa ao conversar sobre segurança e ao aplicar a skill `vulnerability-analysis`. Use estes termos de forma consistente e explique cada um com exemplos simples.

## Vulnerabilidade, ameaça e risco

São três ideias diferentes, e confundir uma com a outra é um erro comum.

| Conceito | O que é | Exemplo |
|----------|---------|---------|
| **Vulnerabilidade** | Uma fraqueza no sistema que pode ser explorada | Um login que monta a query SQL concatenando o que o usuário digita |
| **Ameaça** | Quem ou o que pode explorar a fraqueza | Um atacante na internet testando formulários de login |
| **Risco** | A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causaria | Alto: o login é público e dá acesso a dados de clientes |

Uma forma simples de lembrar: **risco = probabilidade × impacto**.

Analogia: a janela aberta é a vulnerabilidade, o ladrão é a ameaça, e o risco depende de a casa ficar no térreo ou no 20º andar e do que tem de valor lá dentro.

Sem ameaça, ou sem impacto, o risco cai. Por isso a mesma falha pode ser crítica em produção e quase irrelevante num laboratório isolado.

## A tríade CIA

Os três pilares que a segurança protege. Toda falha afeta pelo menos um deles.

- **Confidencialidade:** só quem tem permissão acessa a informação. Quebra: vazamento de dados.
- **Integridade:** a informação não é alterada sem autorização. Quebra: alguém muda um saldo ou apaga registros.
- **Disponibilidade:** o sistema funciona quando precisa. Quebra: o site sai do ar.

O nome vem do inglês *Confidentiality, Integrity, Availability*. Em português também aparece como tríade **CID**.

## Boas práticas

- **Defesa em profundidade:** nunca dependa de uma única proteção. Use várias camadas, para que a falha de uma não comprometa tudo. Exemplo: consulta parametrizada, mais conta de banco com permissão mínima, mais limite de tentativas de login.
- **Menor privilégio:** cada pessoa, serviço ou conta tem só as permissões de que precisa, nada além. Se for comprometida, o estrago fica limitado.
- **Validação de entrada:** trate tudo que vem de fora (formulários, URLs, APIs, arquivos) como não confiável. Valide tipo, tamanho e formato, de preferência com uma lista do que é permitido. A validação ajuda, mas não substitui a correção na causa raiz (como a consulta parametrizada contra SQL Injection).
- **OWASP Top 10:** lista de referência, mantida pela fundação OWASP, com as categorias de risco mais críticas em aplicações web, como Broken Access Control e Injection. É um bom ponto de partida para estudar e revisar código. Consulte a edição mais recente em https://owasp.org/www-project-top-ten/.

## Catálogos de referência

- **CWE** (https://cwe.mitre.org): catálogo de fraquezas de software. Descreve a falha no código. Ex.: CWE-89, SQL Injection.
- **MITRE ATT&CK** (https://attack.mitre.org): catálogo de táticas e técnicas usadas por atacantes. Descreve o comportamento de quem ataca. Ex.: T1190, Exploit Public-Facing Application.
- **CVE** (https://www.cve.org): identificador de uma vulnerabilidade específica, já publicada, num produto real.

Se não tiver certeza de um identificador, confirme na fonte oficial. Não invente códigos.
