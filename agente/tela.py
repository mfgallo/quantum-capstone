"""Tela para usar o agente: uma página que envia o chamado para POST /chamado."""

PAGINA = """<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Atendimento Quantum Commerce</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; }
    textarea { width: 100%; box-sizing: border-box; padding: 10px; font: inherit; }
    button { margin-top: 10px; padding: 10px 20px; font: inherit; cursor: pointer; }
    #saida { margin-top: 24px; padding: 16px; border: 1px solid #ccc; border-radius: 8px; }
    small { color: #666; }
  </style>
</head>
<body>
  <h1>Atendimento Quantum Commerce</h1>
  <p>Conte o que aconteceu com o seu pedido.</p>
  <form id="formulario">
    <textarea id="texto" rows="4" maxlength="1000" required
              placeholder="Ex.: Meu pedido está atrasado há 6 dias úteis"></textarea>
    <button id="botao">Enviar</button>
  </form>
  <div id="saida" hidden>
    <p id="resposta"></p>
    <small id="detalhes"></small>
  </div>
  <script>
    const $ = (id) => document.getElementById(id);
    $("formulario").addEventListener("submit", async (evento) => {
      evento.preventDefault();
      $("botao").disabled = true;
      $("saida").hidden = false;
      $("resposta").textContent = "Analisando...";
      $("detalhes").textContent = "";
      try {
        const retorno = await fetch("/chamado", {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ texto: $("texto").value }),
        });
        if (!retorno.ok) throw new Error(retorno.status);
        const dados = await retorno.json();
        // textContent: o que vem do modelo nunca é interpretado como HTML
        $("resposta").textContent = dados.resposta;
        $("detalhes").textContent =
          `Categoria: ${dados.categoria} · Política: ${dados.documento} · Modelo: ${dados.modelo}`;
      } catch (erro) {
        $("resposta").textContent = "Não foi possível atender agora. Tente de novo.";
      } finally {
        $("botao").disabled = false;
      }
    });
  </script>
</body>
</html>
"""
