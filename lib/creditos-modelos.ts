/**
 * Atribuições de modelos de terceiros.
 * Os campos do pulmão foram lidos de asset.extras do próprio GLB
 * (public/models/healthy/pulmao.glb) e não incluem dado externo.
 */
export interface CreditoModelo {
  arquivo: string;
  titulo: string;
  autor: string;
  fonte: string;
  licenca: string;
  licencaUrl: string;
  modificacao: string;
}

/** Metadados confirmados no GLB do pulmão saudável. */
export const CREDITO_PULMAO: CreditoModelo = {
  arquivo: "public/models/healthy/pulmao.glb",
  titulo: "Realistic Human Lungs",
  autor: "neshallads (https://sketchfab.com/neshallads)",
  fonte:
    "https://sketchfab.com/3d-models/realistic-human-lungs-ce09f4099a68467880f46e61eb9a3531",
  licenca: "CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",
  licencaUrl: "http://creativecommons.org/licenses/by/4.0/",
  modificacao:
    "Texturas convertidas de WebP para KTX2/Basis: ETC1S em 2048 nos mapas de cor, metallicRoughness, occlusion e specular; UASTC com zstd e RDO nos mapas de normal, reduzidos para 1024. A malha com compressão Draco foi preservada.",
};

export const CREDITOS_MODELOS: CreditoModelo[] = [CREDITO_PULMAO];
