import type { Metadata } from "next";
import Link from "next/link";
import { ArrowLeft } from "lucide-react";
import { Logo } from "@/components/layout/Logo";
import { ConteudoCreditos } from "@/components/creditos/ConteudoCreditos";

export const metadata: Metadata = {
  title: "Créditos dos modelos",
  description:
    "Atribuição dos modelos 3D de terceiros usados no VRmed, inclusive o pulmão Realistic Human Lungs.",
};

export default function CreditosPage() {
  return (
    <div className="min-h-dvh">
      <header className="border-b border-border">
        <div className="mx-auto flex h-16 max-w-3xl items-center justify-between px-5">
          <Logo />
          <Link
            href="/"
            className="flex items-center gap-1.5 text-sm text-muted-foreground hover:text-foreground"
          >
            <ArrowLeft className="size-4" />
            Início
          </Link>
        </div>
      </header>

      <main id="conteudo-principal" className="mx-auto max-w-3xl px-5 py-12">
        <h1 className="font-serif text-4xl font-medium tracking-tight">
          Créditos dos modelos
        </h1>
        <p className="mt-3 text-muted-foreground">
          Esta página reúne a atribuição exigida pelas licenças dos arquivos 3D.
          No visualizador, o mesmo texto aparece na aba Créditos das
          Ferramentas, inclusive em VR e AR.
        </p>
        <div className="mt-8">
          <ConteudoCreditos />
        </div>
        <p className="mt-8 text-sm text-muted-foreground">
          <Link href="/viewer" className="text-primary underline-offset-2 hover:underline">
            Voltar ao visualizador
          </Link>
        </p>
      </main>
    </div>
  );
}
