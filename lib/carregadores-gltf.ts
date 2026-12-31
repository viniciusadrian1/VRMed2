import { WebGLRenderer } from "three";
import { KTX2Loader, type GLTFLoader } from "three-stdlib";

/**
 * Decodificador Draco servido de /public/draco.
 * Hospedar localmente evita CDN externa — o visualizador funciona offline.
 */
export const CAMINHO_DECODIFICADOR_DRACO = "/draco/";

/**
 * Transcodificador Basis (KTX2) servido de /public/basis, no mesmo esquema
 * do Draco: arquivos copiados do Three.js instalado, sem depender de CDN.
 */
export const CAMINHO_TRANSCODIFICADOR_BASIS = "/basis/";

let carregadorKTX2: KTX2Loader | null = null;
let suporteDetectado = false;

/**
 * Devolve o KTX2Loader compartilhado. `detectSupport` precisa de um renderer;
 * um canvas temporário basta para escolher ETC/ASTC/S3TC conforme a GPU.
 */
export function obterCarregadorKTX2(): KTX2Loader {
  if (!carregadorKTX2) {
    carregadorKTX2 = new KTX2Loader();
    carregadorKTX2.setTranscoderPath(CAMINHO_TRANSCODIFICADOR_BASIS);
  }
  if (!suporteDetectado && typeof document !== "undefined") {
    const canvas = document.createElement("canvas");
    const renderer = new WebGLRenderer({
      canvas,
      antialias: false,
      alpha: true,
      powerPreference: "low-power",
    });
    carregadorKTX2.detectSupport(renderer);
    renderer.dispose();
    suporteDetectado = true;
  }
  return carregadorKTX2;
}

/**
 * Liga o KTX2Loader ao GLTFLoader do drei/three-stdlib.
 * Modelos sem KTX2 continuam carregando: o loader só entra quando a
 * extensão KHR_texture_basisu está presente.
 */
export function estenderCarregadorGLTF(loader: GLTFLoader): void {
  loader.setKTX2Loader(obterCarregadorKTX2());
}
