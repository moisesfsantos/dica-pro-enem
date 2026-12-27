(() => {
  const box = document.getElementById("checkout-box");
  const planoEl = document.getElementById("plano-selecionado");
  const valorEl = document.getElementById("valor-selecionado");
  const areaPix = document.getElementById("area-pix");
  const statusCheckout = document.getElementById("status-checkout");
  const confirmarBtn = document.getElementById("confirmar-pagamento");

  if (box && planoEl && valorEl) {
    document.querySelectorAll(".btn-assinar").forEach((btn) => {
      btn.addEventListener("click", () => {
        const plano = btn.dataset.plano || "Plano";
        const valor = Number(btn.dataset.valor || 0).toFixed(2).replace(".", ",");
        planoEl.textContent = plano;
        valorEl.textContent = `R$ ${valor}`;
        if (statusCheckout) statusCheckout.textContent = "";
        box.hidden = false;
        box.scrollIntoView({ behavior: "smooth" });
      });
    });

    document.querySelectorAll('input[name="metodo"]').forEach((radio) => {
      radio.addEventListener("change", () => {
        if (areaPix) areaPix.hidden = radio.value !== "pix";
      });
    });

    const LINKS_CHECKOUT = {
  mensal: "https://SEU-LINK-DO-GATEWAY/mensal",
  trimestral: "https://SEU-LINK-DO-GATEWAY/trimestral",
  anual: "https://SEU-LINK-DO-GATEWAY/anual",
};

confirmarBtn?.addEventListener("click", () => {
  const metodo =
    document.querySelector('input[name="metodo"]:checked')?.value || "pix";
  const planoTexto = (planoEl?.textContent || "Plano").trim();
  const chavePlano = planoTexto.toLowerCase();

  const urlBase =
    LINKS_CHECKOUT[chavePlano] ||
    Object.entries(LINKS_CHECKOUT).find(([k]) => chavePlano.includes(k))?.[1];

  if (!urlBase || urlBase.includes("SEU-LINK-DO-GATEWAY")) {
    if (statusCheckout) {
      statusCheckout.textContent = `Pedido iniciado para "${planoTexto}" via ${metodo.toUpperCase()}. Configure o link real em LINKS_CHECKOUT.`;
    }
    return;
  }

  const url = new URL(urlBase);
  url.searchParams.set("metodo", metodo);

  if (statusCheckout) {
    statusCheckout.textContent = `Redirecionando para o pagamento de "${planoTexto}" (${metodo.toUpperCase()})...`;
  }

  window.location.assign(url.toString());
});
  }

  const formContato = document.getElementById("form-contato");
  const statusContato = document.getElementById("status-contato");

  formContato?.addEventListener("submit", async (event) => {
    const action = formContato.getAttribute("action") || "";
    if (action.includes("SEU_ID_AQUI")) {
      event.preventDefault();
      if (statusContato) {
        statusContato.textContent = "Configure o ID do Formspree (ou seu endpoint) no atributo action do formulário.";
      }
      return;
    }

    event.preventDefault();
    const dados = new FormData(formContato);
    try {
      const resp = await fetch(action, {
        method: formContato.method || "POST",
        body: dados,
        headers: { Accept: "application/json" }
      });
      if (resp.ok) {
        formContato.reset();
        if (statusContato) statusContato.textContent = "Mensagem enviada com sucesso.";
      } else if (statusContato) {
        statusContato.textContent = "Não foi possível enviar agora. Tente pelo WhatsApp ou e-mail.";
      }
    } catch {
      if (statusContato) {
        statusContato.textContent = "Falha de rede ao enviar. Verifique sua conexão.";
      }
    }
  });
})();
