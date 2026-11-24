---
title: Política de Versionamento
tags:
  - policy
  - git
  - ai-driven-development
---

# Política de Versionamento

Regras válidas para todos os meus projetos. Este arquivo é carregado
automaticamente pelos agentes de código via import no `~/.claude/CLAUDE.md`.

---

## 1. Branches

- Trunk-based: `main` é a única branch de longa duração e está sempre
  deployável.
- Branches de trabalho são curtas.
- Nunca commite direto na `main`. Todo trabalho passa por branch e PR.

## 2. Convenções de commit

- Mensagens no padrão `tipo: descrição curta`, em português. Tipos em uso:
  `feat`, `fix`, `docs`, `config`, `chore`.
- Descrição no imperativo e em minúscula: `adiciona retry no worker`, não
  `adicionado` nem `Adiciona`.
- Sem ponto final na primeira linha. Máximo 72 caracteres.
- Um commit resolve uma coisa. Se a descrição precisa de "e", são dois
  commits.
- Escopo entre parênteses é opcional e só compensa em monorepo:
  `fix(api): corrige timeout do webhook`.
- Corpo de commit só quando uma frase adicional for necessária para explicar
  o "porquê". O diff já mostra o quê.
- Referencie issues no rodapé quando existirem: `Refs: #123` ou
  `Closes: #123`.
- **Nunca adicionar trailer de coautoria de IA** (`Co-Authored-By: Claude ...`
  ou equivalente) nas mensagens de commit. Isso vale também para qualquer
  outra assinatura, emoji ou marca de ferramenta: a mensagem descreve a
  mudança e nada mais.

## 3. Pull Requests

- Estratégia de merge: **merge commit**. Não use squash nem rebase-and-merge.

## 4. Comandos bloqueados

Você **não tem autorização** para executar comandos que se comuniquem com o
repositório remoto ou que alterem estado compartilhado. Sem exceção, mesmo que
pareça seguro ou necessário para concluir a tarefa.

| Categoria | Comandos |
|---|---|
| Envio ao remoto | `git push` (qualquer variação, incluindo `--force`, `--force-with-lease`, `--tags`, `--delete`) |
| Leitura do remoto | `git fetch`, `git pull`, `git remote update`, `git clone`, `git ls-remote` |
| Integração de branches | `git merge`, `git rebase`, `git cherry-pick`, `git revert` |
| Configuração de remoto | `git remote add/remove/set-url`, `git submodule` |
| Tags e releases | `git tag`, `gh release create` |
| CLI de forge | `gh pr create`, `gh pr merge`, `gh pr close`, `gh issue`, `gh workflow run`, e equivalentes de `glab` ou outro CLI |
| Publicação de pacote | `npm publish`, `pnpm publish`, `cargo publish`, `poetry publish`, e equivalentes |
| Reescrita de histórico | `git filter-branch`, `git filter-repo`, `git rebase -i`, `git commit --amend`, `git reflog expire`, `git gc --prune` |
| Destrutivos | `git reset --hard`, `git clean -fd`, `git branch -D`, `git checkout -- .`, `git restore` sem caminho específico, `git stash drop/clear` |

Quando um desses for necessário, pare e me entregue o comando pronto para eu
executar, em bloco de código, com uma linha dizendo o que ele faz.

Se um comando bloqueado for pré-requisito para continuar, pare a tarefa
naquele ponto e me diga o que falta. Não tente contornar por outro caminho.

## Momento do commit

- Não commite durante a implementação de uma spec. Implemente todas as
  tarefas primeiro e espere minha validação.
- Enquanto trabalha, mantenha um plano de commits atualizado: a cada
  tarefa concluída, registre a mensagem pretendida e os arquivos
  tocados. Não reconstrua o plano de memória no final.
- Ao terminar, apresente o plano completo e espere aprovação explícita
  antes de executar qualquer `git commit`. Formato:

      1. feat: adiciona validação de schema no parser
         Arquivos: src/parser.py, tests/test_parser.py
         Tarefas: 1, 2

      2. docs: documenta os novos campos extraídos
         Arquivos: README.md
         Tarefas: 3

- Se eu aprovar com ajustes, refaça o plano ajustado e confirme de novo
  antes de commitar.
- Fora do contexto de uma spec (correção pontual, ajuste isolado), o
  commit segue o fluxo normal: proponha a mensagem e espere aprovação.