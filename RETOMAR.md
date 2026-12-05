# Onde parei e como retomar

Parada em 04/12/2026. Prazo da entrega: 09/01/2027 (se a turma for 2AIER).

## O que foi feito

| Etapa | Notebook | Onde ficou salvo |
| --- | --- | --- |
| Conhecer o agente | `01-agente`, `02-por-dentro` | notebooks |
| Gate no GitHub com OpenAI (`gpt-4.1-mini`) | `03-esteira-etapa1` | secret e variables do repositório |
| Gate reprovando (PR #1, `fraude_vendedor` 0%) | `04-reprovacao` | PR #1 e `docs/evidencias/gate-reprovado.md` |
| `main` protegida com os dois checks | pelo site | configuração do repositório |
| Regiões do Azure: `eastus2`, `eastus`, `chilecentral` | `05-staging-regioes` | este arquivo |
| Staging e deploy pela esteira (PR #2) | `06-staging-criar`, `07-publicar-staging` | `.github/workflows/deploy.yml` |
| Produção com aprovação manual (PR #3) | `08-producao` | `deploy.yml` e environment `producao` |
| Tela `/tela` (PR #4) | `09-tela` | `agente/tela.py` |

## Ambiente do Azure: APAGADO

O grupo `rg-quantum-capstone` (plano B1 e os dois sites) foi apagado. Os endereços não respondem mais.
O código, os workflows, os secrets e as variables continuam no GitHub.

## Religar o ambiente (para continuar ou entregar)

1. `az login`, se pedir.
2. Notebook `06-staging-criar`: rodar **todas** as células (cola a chave da OpenAI).
3. Notebook `08-producao`: rodar **só** Preparar, A1, A2 e A3. Não rodar a parte B (já está feita).
4. Publicar: `gh workflow run deploy.yml -R mfgallo/quantum-capstone`
5. Em Actions, aprovar a produção (**Review deployments → producao → Approve**).
6. Conferir `/tela` nos dois endereços.

Se um nome de site estiver em uso, mudar `APP` no notebook; a variable do GitHub é atualizada por ele.

**O ambiente precisa estar no ar durante a correção** (até 20 dias após o prazo).

## Refazer tudo do zero, para treinar

Neste repositório os notebooks 04, 07, 08 (parte B) e 09 não rodam de novo, porque as mudanças já existem.
Para repetir: criar outro repositório com **Use this template** e trocar, nos notebooks, o nome
`mfgallo/quantum-capstone` e os nomes dos sites.

## O que falta

- [ ] Gate: 12 exemplos por categoria, nova nota mínima, nova baseline
- [ ] Prompts usados para o plano de testes (`docs/prompts.md`)
- [ ] GitOps: `agents.yaml` de staging e produção
- [ ] Estratégia de rollout (sugestão: shadow) com diagrama
- [ ] Book de métricas
- [ ] Prints das telas do GitHub (esteira verde, pausa de aprovação, merge bloqueado)
- [ ] Documento, pitch de 5 minutos e envio no portal

Observação para o pitch: o robô respondeu "já registramos a denúncia" sem ter executado nada, e o gate não percebe.

Plano completo: `PLANO.md`. Respostas do ambiente no ar: `docs/evidencias/`.
