# Configuração do multiagente por ambiente

```text
gitops/
├── staging/agents.yaml   o que vale no staging
└── prod/agents.yaml      o que vale em produção
```

Cada arquivo declara, para o roteador e para cada especialista: modelo, versão do prompt,
`temperature`, `top_p` e `max_tokens`. Também declara as feature flags do ambiente.

## Como uma mudança chega à produção

1. Pull Request alterando `staging/agents.yaml`.
2. Os testes e o agent gate precisam passar.
3. Depois do merge, a mudança é conferida no staging.
4. Outro Pull Request copia o valor para `prod/agents.yaml`.

Para voltar atrás: reverter o Pull Request. O histórico do Git mostra quem mudou, quando e por quê.

## Limites atuais

- Esta é a estrutura proposta: o agente ainda **não lê** estes arquivos. Ele usa as variáveis de
  ambiente e os valores do código, que hoje coincidem com o que está declarado.
- As feature flags descrevem controles a implementar.
- `gpt-4.1-mini` é um apelido de modelo; o próximo passo é fixar a versão datada.

As pastas `base/`, `overlays/` e `apps/` são o exemplo com Kubernetes do template (Aula 3)
e não são usadas por este deploy.
