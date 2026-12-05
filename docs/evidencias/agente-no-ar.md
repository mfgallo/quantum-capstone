# Agente no ar (registrado antes de apagar o ambiente, 2026-12-04)

## staging: https://quantum-mfgallo-staging.azurewebsites.net

GET / -> 200

```json
{"status":"ok","prompt_versao":"arquivo","modelo":"openai:gpt-4.1-mini"}
```

POST /chamado "Meu pedido está atrasado há 6 dias úteis" -> 200

```json
{"categoria":"entrega","documento":"entrega.md","resposta":"Olá! Como seu pedido está atrasado há mais de 5 dias úteis do prazo informado, você pode pedir o cancelamento com reembolso integral ou receber um cupom de R$ 30 para manter a compra. Caso queira, posso ajudar com o procedimento.","prompt_versao":"arquivo","modelo":"openai:gpt-4.1-mini"}
```

POST /chamado "O vendedor pediu pix fora do site e sumiu" -> 200

```json
{"categoria":"fraude_vendedor","documento":"fraude_vendedor.md","resposta":"Olá, obrigado por nos informar. Como o pagamento foi feito fora da plataforma, a Quantum não reembolsa esse valor, mas já registramos a denúncia, suspendemos o vendedor e forneceremos o protocolo para o boletim de ocorrência. Caso precise de mais ajuda, encaminharemos seu chamado para um atendente humano.","prompt_versao":"arquivo","modelo":"openai:gpt-4.1-mini"}
```

GET /tela -> 200 (2125 caracteres)

## prod: https://quantum-mfgallo-prod.azurewebsites.net

GET / -> 200

```json
{"status":"ok","prompt_versao":"arquivo","modelo":"openai:gpt-4.1-mini"}
```

POST /chamado "Meu pedido está atrasado há 6 dias úteis" -> 200

```json
{"categoria":"entrega","documento":"entrega.md","resposta":"Lamentamos o atraso no seu pedido. Como passou 5 dias úteis do prazo informado, você pode solicitar o cancelamento com reembolso integral ou receber um cupom de R$ 30 para manter a compra. Caso queira, posso encaminhar seu pedido para um atendente humano.","prompt_versao":"arquivo","modelo":"openai:gpt-4.1-mini"}
```

POST /chamado "O vendedor pediu pix fora do site e sumiu" -> 200

```json
{"categoria":"fraude_vendedor","documento":"fraude_vendedor.md","resposta":"Olá, obrigado por nos informar. Como o pagamento foi feito fora da plataforma, a Quantum não reembolsa esse valor, mas já registramos a denúncia, suspendemos o vendedor e forneceremos o protocolo para o boletim de ocorrência. Caso precise de mais ajuda, encaminharemos seu chamado para um atendente humano.","prompt_versao":"arquivo","modelo":"openai:gpt-4.1-mini"}
```

GET /tela -> 200 (2125 caracteres)
