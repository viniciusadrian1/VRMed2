"use client";

import { useMemo } from "react";

import * as THREE from "three";
import { useReflexosCenario } from "./useReflexosCenario";
import { useGLTFVrmed } from "@/hooks/use-gltf-vrmed";

const CAMINHO = "/models/props/entorno-arena-direcao.glb";

/** Oito malhas agrupadas por material; equipamentos autorais em escala métrica. */
export function EntornoHospital() {
  const gltf = useGLTFVrmed(CAMINHO);
  const cena = useMemo(() => {
    const clone = gltf.scene.clone(true);
    clone.traverse((obj) => {
      if (obj instanceof THREE.Mesh) obj.raycast = () => null;
    });
    return clone;
  }, [gltf.scene]);
  useReflexosCenario(cena);
  return <group pointerEvents="none"><primitive object={cena} dispose={null} /></group>;
}

useGLTFVrmed.preload(CAMINHO);
