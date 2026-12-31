# Créditos e licenças de terceiros

Este arquivo registra atribuições exigidas pelas licenças dos modelos 3D.
Os dados abaixo foram lidos dos metadados (`asset.extras`) do próprio GLB.

## Pulmão saudável

- **Título:** Realistic Human Lungs
- **Autor:** neshallads (https://sketchfab.com/neshallads)
- **Fonte:** https://sketchfab.com/3d-models/realistic-human-lungs-ce09f4099a68467880f46e61eb9a3531
- **Licença:** [CC-BY-4.0](http://creativecommons.org/licenses/by/4.0/)
- **Arquivo no aplicativo:** `public/models/healthy/pulmao.glb`
- **Modificação:** as texturas WebP foram convertidas para KTX2/Basis: ETC1S em
  2048 nos mapas de cor, metallicRoughness, occlusion e specular; UASTC com
  zstd e RDO nos mapas de normal, reduzidos para 1024. A malha com compressão
  Draco foi preservada.

A atribuição também aparece no aplicativo, em `/creditos` e na aba Créditos
do visualizador (a mesma aba é reutilizada nos painéis de VR/AR).

O arquivo original, anterior à conversão, permanece em
`modelos-originais/healthy/pulmao.glb` até a validação visual. Para reverter:

```bash
cp modelos-originais/healthy/pulmao.glb public/models/healthy/pulmao.glb
```

Outros créditos de props continuam em `public/models/props/CREDITS.md`.
