import { CREDITOS_MODELOS } from "@/lib/creditos-modelos";

/** Texto de atribuição no formato pedido pela CC-BY-4.0. */
export function ConteudoCreditos({ compacto = false }: { compacto?: boolean }) {
  return (
    <div className={compacto ? "space-y-4 p-3 text-sm" : "space-y-6"}>
      <p className={compacto ? "text-muted-foreground" : "text-muted-foreground"}>
        Modelos de terceiros usados no VRmed. A licença Creative Commons
        Atribuição 4.0 exige título, autor, fonte, licença e indicação de
        modificação.
      </p>
      {CREDITOS_MODELOS.map((credito) => (
        <article
          key={credito.arquivo}
          className="rounded-xl border border-border bg-card p-4"
        >
          <h2 className="font-serif text-lg font-medium">{credito.titulo}</h2>
          <dl className="mt-3 space-y-2 text-sm">
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
                Autor
              </dt>
              <dd>
                <a
                  href="https://sketchfab.com/neshallads"
                  className="text-primary underline-offset-2 hover:underline"
                  target="_blank"
                  rel="noreferrer"
                >
                  {credito.autor}
                </a>
              </dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
                Fonte
              </dt>
              <dd>
                <a
                  href={credito.fonte}
                  className="break-all text-primary underline-offset-2 hover:underline"
                  target="_blank"
                  rel="noreferrer"
                >
                  {credito.fonte}
                </a>
              </dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
                Licença
              </dt>
              <dd>
                <a
                  href={credito.licencaUrl}
                  className="text-primary underline-offset-2 hover:underline"
                  target="_blank"
                  rel="noreferrer"
                >
                  {credito.licenca}
                </a>
              </dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
                Modificação
              </dt>
              <dd>{credito.modificacao}</dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
                Arquivo no aplicativo
              </dt>
              <dd className="font-mono text-xs">{credito.arquivo}</dd>
            </div>
          </dl>
        </article>
      ))}
    </div>
  );
}
