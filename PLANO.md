# Plano de execução — Capstone Quantum Commerce (Deploy and CI/CD)

**Prazo:** 09/01/2027 (turma 2AIER; confirme a sua). Em 04/12/2026 faltam 36 dias. **Grupo:** 2 a 4 pessoas.

## O que será construído

```text
Pull Request
  → lint + testes unitários
  → eval do agente (promptfoo + OpenAI)
  → agent gate por categoria ── reprovou? bloqueia o merge
  → merge na main
  → deploy em STAGING → smoke test
  → aprovação manual
  → deploy em PRODUÇÃO → front (formulário) consumindo o agente
```

## Como vamos trabalhar

- **Ambiente:** GitHub Codespaces (Linux, igual ao runner do CI; já instala as ferramentas).
- **Um notebook por fase** em `notebooks/`. Cada um tem: o conceito, as células para executar, o resultado
  esperado, um exercício de quebrar de propósito e perguntas para você responder com suas palavras.
- O notebook é o guia de estudo. O sistema fica nos arquivos de verdade (`.py`, `.yml`, `.yaml`).
- Os notebooks são criados um de cada vez. Só avançamos quando você entender e o critério de pronto passar.
- **Desde o primeiro dia:** guardar os prompts usados em `docs/prompts.md` e os prints em `docs/evidencias/`.

## LLM: OpenAI (no lugar do Ollama)

Vale para o desenvolvimento, o gate e a produção. O código já aceita; muda só a configuração.

| Onde | Configuração |
| --- | --- |
| Codespace | Variáveis de ambiente `LLM_PROVEDOR=openai`, `LLM_BASE_URL`, `LLM_MODELO`, `LLM_API_KEY` (chave como secret do Codespaces) |
| GitHub Actions | Variables `LLM_BASE_URL` e `LLM_MODELO`; secret `LLM_API_KEY` |
| Web Apps (staging e produção) | As mesmas quatro, nas configurações de cada app |

- `LLM_BASE_URL=https://api.openai.com/v1`
- `LLM_MODELO=gpt-4.1-mini` (confirmar disponibilidade na conta). O código envia `max_tokens` e `seed`, e alguns
  modelos mais novos recusam `max_tokens`.
- A API é paga por uso (a assinatura do ChatGPT não a inclui): **definir um limite de gasto**.
- A chave nunca vai para o chat, notebook salvo ou commit.
- A URL do agente é pública e sem autenticação: quem a tiver consome os créditos.
- O enunciado sugere Ollama para o gate: **confirmar com o professor** e justificar a escolha no documento.

## Diferenças entre o enunciado e o template

| Enunciado | O que existe no repositório | O que fazer |
| --- | --- | --- |
| 200 chamados anotados | 36 (6 por categoria) | Pedir a base ao professor ou estender |
| `agente/atender.py`, `atender(texto, categoria)` | `agente/atendimento.py`, `atender(chamado)` | Manter o do template e confirmar com o professor |
| `front/app.py` (Streamlit) | Não existe | Criar um formulário HTML na própria API |
| `demonstrar_regressao.sh` | Não existe | Criar a demonstração |
| `tutoriais/` (Cloudflare, FreeLLMAPI) | Não existe | Buscar no portal da FIAP |
| Gate bloqueia (`required: true` no workflow) | Não há isso nos workflows | Configurar a proteção da `main` com check obrigatório |
| Stage e Deploy | Um deploy só | Criar staging e produção |
| AWS Academy indisponível | O deploy automático é o da AWS | Desativar o da AWS e automatizar o do Azure |

## Atenção ao agent gate

Hoje o piso é 50% e a tolerância é 34 pontos. O enunciado sugere piso de 70–80% e dá como exemplo que
uma queda de 80% para 60% deve bloquear. Com a configuração atual, essa queda de 20 pontos **passa**.

- Com 6 casos por categoria, cada caso vale 17 pontos e o ruído do modelo chega a 2 casos.
- A baseline atual tem categorias em 66,7%, abaixo de um piso de 70%.
- A baseline e os limites foram calibrados com o `qwen2.5:3b`: com a OpenAI, medir tudo de novo.
- Solução: aumentar o dataset (12 a 15 por categoria), melhorar prompts, medir o ruído e só então apertar os limites.
- Corrigir também: se uma categoria da baseline sumir do resultado, `avaliar()` não acusa.

## Fases

### Fase 0 — Preparação (semana 1: até 11/12)
- [ ] Confirmar grupo, turma e prazo
- [ ] Criar o repositório do grupo com **Use this template** (público) e abrir o Codespace
- [ ] Ativar o Azure for Students e rodar `azure/criar-webapp.sh --diagnostico` (**fazer já: é o maior risco**)
- [ ] Criar a chave de API da OpenAI, definir limite de gasto e cadastrá-la como secret
- [ ] Perguntar ao professor sobre os itens que faltam no template e sobre o uso da OpenAI no gate

**Pronto quando:** `pytest` passa no Codespace e há pelo menos uma região Azure `OK`.

### Fase 1 — Entender o agente (semana 1) · `notebooks/01-agente.ipynb`
Roteador → RAG → especialista; provedores `simulado` e `openai`; API FastAPI; testes unitários e lint.
Se o grupo tiver o próprio multiagente, ele entra aqui, atrás de `atender()`.

**Pronto quando:** você explica o caminho de um chamado e o que um teste unitário não consegue medir.

### Fase 2 — Eval e agent gate (semana 2: até 18/12) · `notebooks/02-gate.ipynb` · peso 20% · Aulas 2 e 6
- [ ] Rodar o promptfoo e ler as três camadas (roteamento, recuperação, resposta)
- [ ] Estender o golden dataset
- [ ] Rodar 2 ou 3 vezes para medir o ruído; definir e justificar `limites.yaml`
- [ ] Salvar a baseline e provocar uma regressão em `fraude_vendedor`
- [ ] Escrever o plano de testes com IA e registrar os prompts

**Pronto quando:** o gate aprova o agente padrão e reprova a regressão, mesmo com a média igual ou maior.

### Fase 3 — Esteira e deploy (semana 3: até 25/12) · `notebooks/03-esteira.ipynb` · peso 30% · Aulas 1, 2 e 6
- [ ] CODEOWNERS e proteção da `main` com checks obrigatórios
- [ ] Abrir um PR que o gate reprova e guardar o print
- [ ] Criar os Web Apps de staging e produção (os dois no mesmo plano B1)
- [ ] Workflow: gate → staging → smoke test → aprovação → produção
- [ ] Configurar a OpenAI nos Web Apps de staging e produção
- [ ] Formulário HTML para consumir o agente

**Pronto quando:** um merge publica sozinho em staging e, após aprovação, em produção.

O plano B1 consome o crédito de estudante (cerca de US$ 13/mês). Apagar os recursos depois da correção,
que sai em até 20 dias após o prazo.

### Fase 4 — GitOps (semana 4: até 01/01) · `notebooks/04-gitops.ipynb` · peso 15% · Aula 3
- [ ] Praticar Argo CD, *drift* e policy-as-code no kind
- [ ] Criar `agents.yaml` em staging e produção: prompt e modelo por sub-agente, `temperature`, `top_p`,
      feature flags
- [ ] Opcional: o agente ler esse arquivo de verdade

**Pronto quando:** promover uma versão de staging para produção é um PR.

### Fase 5 — Rollout e métricas (semana 4) · `notebooks/05-rollout-metricas.ipynb` · pesos 15% e 10% · Aulas 4 e 5
- [ ] Praticar canary e rollback com o alias local (`classificador/deploy/alias_local.py`, sem AWS)
- [ ] Escolher a estratégia. Sugestão: **shadow**, porque a versão nova é avaliada sem responder ao cliente
- [ ] Diagrama do tráfego e critérios de promoção e rollback
- [ ] SLIs/SLOs de disponibilidade e latência do pipeline
- [ ] Métricas do agente: acerto por categoria e taxa de "não sei" quando deveria saber
- [ ] Bônus: simulação de shadow; Prompt Registry no MLflow local

**Pronto quando:** cada métrica tem fórmula, meta, limite de alerta e fonte do dado.

### Fase 6 — Entrega (semana 5: até 07/01, com 2 dias de folga)
- [ ] Documento: diagrama da esteira (etapa e ferramenta), GitOps, rollout, métricas, região e modelo do Azure
- [ ] README com a URL do agente e do front
- [ ] Evidências: esteira passando e gate reprovando
- [ ] Prompts do plano de testes (unitários e eval)
- [ ] Pitch de 5 minutos, com todos do grupo (Teams ou YouTube não listado)
- [ ] Testar todos os links numa janela anônima e enviar no portal

## Riscos

| Risco | Plano B |
| --- | --- |
| Nenhuma região Azure disponível | Cloudflare Workers ou provider local via Docker (ambos aceitos) |
| Custo ou limite de requisições da OpenAI | Limite de gasto; iterar com poucos casos; voltar ao Ollama (apagar `LLM_BASE_URL` e `LLM_MODELO`) |
| Chave exposta ou abuso da URL pública | Revogar a chave e criar outra; apagar os Web Apps após a correção |
| Horas do Codespaces (~60 h/mês em 2 núcleos) | Parar o Codespace ao terminar |
| Fim de ano | Deploy funcionando antes de 25/12 |
