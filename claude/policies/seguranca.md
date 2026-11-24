---
title: Política de Segurança
tags:
  - policy
  - security
  - ai-driven-development
---

# Política de Segurança

Regras válidas para todos os meus projetos. Onde houver `<placeholder>`, o
`CLAUDE.md` do projeto específico preenche o valor real (ver seção final).

---

## 1. Dados sensíveis, credenciais e segredos

- **Nunca leia, imprima, resuma ou envie a qualquer ferramenta externa**
  (incluindo chamadas de modelo, buscas web, artifacts, MCPs) o conteúdo de:
  - `.env` e qualquer arquivo de variáveis de ambiente ou segredos;
  - tokens, chaves de API, certificados digitais e perfis de certificado,
    cookies de sessão de qualquer portal ou serviço autenticado;
  - dados pessoais, dados fiscais, documentos de identificação, ou qualquer
    dado de cliente/usuário presente em diretórios de dados do projeto;
  - credenciais de banco de dados, filas de mensageria, ou qualquer string
    de conexão.
- Se precisar validar que uma variável existe, verifique apenas se a
  **chave** está presente (ex.: `grep` pelo nome da variável), nunca exiba
  o **valor**.
- Nunca copie dados sensíveis para logs, mensagens de commit, PRs, ou para
  fora do ambiente local.
- Arquivos de diagnóstico, notebooks ou exports que contenham dados reais
  devem ser tratados como sensíveis — não abrir o conteúdo além do
  necessário para a tarefa em questão, e nunca republicar esse conteúdo.

## 2. Fontes de dados de produção

- **Proibido qualquer comando de leitura ou escrita** em fontes de dados de
  produção: unidades de rede, buckets, datalakes, ou qualquer caminho
  apontado por variáveis de ambiente que resolvam para ambiente real
  (ex.: `<VAR_DE_CAMINHO_PRODUCAO>`).
- Isso vale para todas as formas de acesso: listagem de diretório, leitura
  de arquivo, scripts que abram esses caminhos, comandos de
  cópia/movimentação/exclusão, etc.
- Se uma tarefa exigir inspecionar dados de produção, **não acesse
  diretamente** — peça ao usuário para fornecer uma amostra local,
  sintética ou já anonimizada.
- Isso inclui não rodar scripts de teste/diagnóstico apontando variáveis de
  ambiente para o caminho real de produção sem confirmação explícita do
  usuário.

## 3. Comandos destrutivos

- Qualquer comando que apague, sobrescreva em massa, force-push, resete
  histórico do git, trunque tabelas, dropar bancos/filas, ou remova
  diretórios (`rm -rf`, `Remove-Item -Recurse -Force`, `git reset --hard`,
  `git push --force`, `DROP TABLE`, `TRUNCATE`, `docker compose down -v`,
  etc.) **exige autorização explícita do usuário nesta conversa**, mesmo
  que uma ação parecida já tenha sido aprovada antes.
- Autorização dada para um comando específico não se estende a comandos
  futuros semelhantes — confirme de novo a cada vez que a ação for
  irreversível ou afetar dados fora do próprio workspace de código.
- Nunca execute esses comandos "para testar" ou como parte de exploração —
  proponha o comando e espere confirmação.

## 4. Dependências

- **Não adicione, atualize ou remova dependências** (gerenciador de pacotes
  do projeto, ambiente virtual, lockfile) sem autorização explícita do
  usuário para aquela dependência específica.
- Isso inclui dependências transitivas trazidas por uma nova lib. Ao propor
  uma dependência nova, explique por que é necessária e aguarde aprovação
  antes de instalar.

## 5. Escopo local

- Todo trabalho deste agente deve ser **local ao workspace do repositório**.
  Não iniciar deploys, não publicar em ambientes remotos, não subir dados
  para storage externo, não acionar serviços em produção a partir de
  execuções exploratórias.
- Testes e diagnósticos devem usar o ambiente local (containers locais,
  variáveis de ambiente de teste, credenciais de teste) — nunca o serviço
  ou dado de produção, a menos que o usuário peça isso explicitamente e a
  ação não seja destrutiva.
- Não instalar softwares no sistema além do necessário para rodar o projeto
  localmente, e mesmo isso apenas com autorização (ver item 4).

---

## Preenchimento por projeto

Esta policy é genérica. Cada projeto complementa no seu próprio
`CLAUDE.md` (não aqui) os valores concretos, por exemplo:

```markdown
## Específico deste projeto

- Unidades/caminhos de produção proibidos (item 2): `S:\`, `Y:\`,
  `ROOT_DATALAKE`, `ROOT_DATALAKE_TESTE`, `PARQUET_FALTANTES_PATH`.
- Variáveis de segredo com prefixo reservado (item 1): `ACCESS_TOKEN_*`,
  `REFRESH_TOKEN_*`, `PLAYWRIGHT_PROFILE_CERT_*`, `POSTGRES_*`,
  `RABBITMQ_*`.
- Serviços de produção que nunca devem ser acionados por execuções
  exploratórias (item 5): portal SIGA, RabbitMQ de produção, PostgreSQL
  de produção.
```
