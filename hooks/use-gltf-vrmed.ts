"use client";

import { useGLTF } from "@react-three/drei";
import {
  CAMINHO_DECODIFICADOR_DRACO,
  estenderCarregadorGLTF,
} from "@/lib/carregadores-gltf";

/**
 * useGLTF do projeto: Draco e Basis locais. Todos os GLBs passam por aqui
 * para o pulmão KTX2 carregar e os demais modelos seguirem iguais.
 */
export function useGLTFVrmed(caminho: string) {
  return useGLTF(
    caminho,
    CAMINHO_DECODIFICADOR_DRACO,
    true,
    estenderCarregadorGLTF,
  );
}

useGLTFVrmed.preload = (caminho: string) => {
  useGLTF.preload(
    caminho,
    CAMINHO_DECODIFICADOR_DRACO,
    true,
    estenderCarregadorGLTF,
  );
};

useGLTFVrmed.clear = (caminho: string) => {
  useGLTF.clear(caminho);
};
