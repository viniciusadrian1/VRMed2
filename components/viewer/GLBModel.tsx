"use client";

import { useEffect, useMemo } from "react";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { disposeMaterials } from "@/lib/model-utils";
import { aplicarMaterialOsso } from "@/lib/material-osso";
import { useVRMedStore } from "@/lib/store";
import type { OrganDefinition } from "@/types";
import { useGLTFVrmed } from "@/hooks/use-gltf-vrmed";

/**
 * Carrega um modelo `.glb` via useGLTFVrmed (Draco e KTX2/Basis locais).
 * A cena é clonada para isolar esta instância do cache do loader; os materiais
 * clonados são liberados ao desmontar, cumprindo o requisito de `dispose()`.
 */
export function GLBModel({
  path,
  onReady,
  explosao,
}: {
  path: string;
  onReady: () => void;
  /** Modelo que se separa em partes pela animação do arquivo (o crânio). */
  explosao?: OrganDefinition["explosao"];
}) {
  const gltf = useGLTFVrmed(path);
  const scene = useMemo(() => gltf.scene.clone(true), [gltf.scene]);
  const invalidate = useThree((s) => s.invalidate);
  const ateSegundos = explosao?.ateSegundos;

  useEffect(() => {
    onReady();
    // onReady clona os materiais: o ajuste nunca contamina o GLB em cache.
    if (path === "/models/organs/cranio.glb") aplicarMaterialOsso(scene);
    invalidate();
    return () => disposeMaterials(scene);
  }, [scene, onReady, path, invalidate]);

  // Abertura: a animação do arquivo nunca toca sozinha. O instante dela segue
  // `explosao` do store — o controle deslizante na tela e o analógico
  // esquerdo no VR — e o modelo fica parado onde a pessoa soltou.
  //
  // Depois do efeito acima de propósito: a normalização mede o modelo
  // fechado, e só então a pose da abertura é aplicada.
  useEffect(() => {
    const clipe = gltf.animations[0];
    if (!ateSegundos || !clipe) return;
    const mixer = new THREE.AnimationMixer(scene);
    const acao = mixer.clipAction(clipe);
    acao.play();
    acao.paused = true;
    const aplicar = (fracao: number) => {
      acao.time = THREE.MathUtils.clamp(fracao, 0, 1) * ateSegundos;
      mixer.update(0); // aplica a pose do instante, sem avançar o relógio
      invalidate();
    };
    aplicar(useVRMedStore.getState().explosao);
    const cancelar = useVRMedStore.subscribe((estado, antes) => {
      if (estado.explosao !== antes.explosao) aplicar(estado.explosao);
    });
    return () => {
      cancelar();
      mixer.stopAllAction();
      mixer.uncacheRoot(scene);
    };
  }, [scene, gltf.animations, ateSegundos, invalidate]);

  return <primitive object={scene} />;
}
