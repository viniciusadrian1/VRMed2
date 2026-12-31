# Orçamento de desempenho para Meta Quest — VRMed2

**ESTIMATIVA.** Nenhum teste foi feito em Quest 2 ou Quest 3. Os dados de geometria, dimensões de imagem, tamanho de arquivo e compressão foram lidos dos arquivos do VRMed2 no commit `49636ca`. A memória de GPU é calculada a partir desses dados. Todos os orçamentos e metas deste documento são **suposições propostas**, a calibrar nos óculos.

Data: 31/12/2026 (Brasília).

## Meta de desempenho definida pelo Head

- **Quest 2 a 72 Hz:** mínimo obrigatório de **72 FPS sustentados em cada cena**.
- **Quest 3 a 72 Hz:** mínimo obrigatório de **72 FPS sustentados em cada cena**.
- **Quest 3 a 90 Hz:** **90 FPS sustentados são desejáveis**.

A aprovação depende de medição no próprio aparelho, durante uma sessão prolongada em cada cena, com interação, cortes e abertura de painéis. Os limites estimados abaixo ajudam a preparar esse teste, mas um modelo classificado como **OK** não comprova que a cena sustenta a taxa de quadros. Uma cena que fique abaixo de 72 FPS sustentados no aparelho-alvo deve ser considerada **reprovada**, independentemente da classificação dos modelos.

## 1. Referências publicadas

A documentação da Meta abaixo é principalmente para Unity; não é um limite específico garantido para WebXR.

| Referência | O que foi publicado |
|---|---|
| Meta, testes e análise de desempenho — [link](https://developers.meta.com/horizon/documentation/unity/unity-perf/) | Aplicativos interativos devem atingir no mínimo 72 FPS. Triângulos: **Quest 2/Pro 750 mil–1 milhão**; **Quest 3/3S 1,3–1,8 milhão**. Chamadas de desenho Quest 2/Pro: **80–200** em simulação pesada, **200–300** média, **400–600** leve. Quest 3/3S: **200–300**, **400–600** e **700–1000**, respectivamente. A Meta ressalta que os valores variam. |
| Meta, boas práticas de desempenho em WebXR — [link](https://developers.meta.com/horizon/documentation/web/webxr-perf-bp) | O navegador acrescenta sobrecarga. Recomenda limitar materiais PBR e mapas de textura, evitar sombras em tempo real e transparências, e usar **KTX2/Basis Universal**. Não publica uma tabela numérica própria de orçamento por cena. |
| Meta, fluxo de otimização WebXR — [link](https://developers.meta.com/horizon/documentation/web/webxr-perf-workflow/) | Recomenda medir, unir malhas pequenas, usar instanciação e renderização em múltiplas vistas, e foveação fixa. |
| Meta, controle de frequência WebXR — [link](https://developers.meta.com/horizon/documentation/web/webxr-frames/) | Consultar `session.frameRate` e `supportedFrameRates`; 90 Hz corresponde a aproximadamente 11 ms. A chamada `updateTargetFrameRate()` altera a frequência. |
| Meta, memória — [link](https://developers.meta.com/horizon/documentation/unreal/po-memory-ram) | Limites de memória para aplicativos nativos: Quest 2 **4,4 GiB**, Quest 3 **5,75 GiB**. **Não são orçamentos de textura nem memória disponível para uma página WebXR.** |
| Three.js, KTX2Loader — [link](https://threejs.org/docs/pages/KTX2Loader.html) | Carrega KTX2 e transcodifica para formatos comprimidos suportados pela GPU. |
| Three.js, limpeza e descarte — [limpeza](https://threejs.org/manual/pages/cleanup.html), [descarte](https://threejs.org/manual/pages/how-to-dispose-of-objects.html) | Geometrias, materiais e texturas precisam ser liberados com `dispose()` quando não são mais usados. |
| Three.js, WebXR — [link](https://threejs.org/manual/pages/webxr-basics.html) | Referência de integração de VR com Three.js. |
| Khronos, guia KTX — [link](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXDeveloperGuide.md) | UASTC usa blocos 4×4 de 16 bytes e precisa ser transcodificado para um formato da GPU. |

## 2. Suposições e orçamento por cena

**Suposições:** usar o Quest 2 como base comum; reservar margem para o navegador, os painéis de interface e os controladores; manter sombras desligadas em XR, como já ocorre nas principais cenas do VRMed2. Os orçamentos do Quest 3 a 90 Hz reduzem triângulos e chamadas de desenho em 20% em relação ao Quest 3 a 72 Hz (72/90 = 0,8). Essa redução linear é uma simplificação. A memória de texturas permanece igual nas duas frequências, porque não depende diretamente da taxa de quadros.

Tempo disponível por quadro, calculado: **72 Hz = 13,89 ms**; **90 Hz = 11,11 ms**.

| Cena | Dispositivo e frequência | Meta | Triângulos | Chamadas de desenho | Texturas |
|---|---|---|---:|---:|---:|
| Visualizador e questionário | Quest 2 — 72 Hz | 72 FPS mínimos | 400.000 | 100 | 192 MiB |
| Visualizador e questionário | Quest 3 — 72 Hz | 72 FPS mínimos | 700.000 | 200 | 320 MiB |
| Visualizador e questionário | Quest 3 — 90 Hz | 90 FPS desejáveis | 560.000 | 160 | 320 MiB |
| Comparação | Quest 2 — 72 Hz | 72 FPS mínimos | 450.000 | 120 | 256 MiB |
| Comparação | Quest 3 — 72 Hz | 72 FPS mínimos | 800.000 | 220 | 384 MiB |
| Comparação | Quest 3 — 90 Hz | 90 FPS desejáveis | 640.000 | 176 | 384 MiB |
| Sala de estudos | Quest 2 — 72 Hz | 72 FPS mínimos | 500.000 | 150 | 256 MiB |
| Sala de estudos | Quest 3 — 72 Hz | 72 FPS mínimos | 900.000 | 250 | 384 MiB |
| Sala de estudos | Quest 3 — 90 Hz | 90 FPS desejáveis | 720.000 | 200 | 384 MiB |
| Arena | Quest 2 — 72 Hz | 72 FPS mínimos | 500.000 | 150 | 256 MiB |
| Arena | Quest 3 — 72 Hz | 72 FPS mínimos | 900.000 | 250 | 384 MiB |
| Arena | Quest 3 — 90 Hz | 90 FPS desejáveis | 720.000 | 200 | 384 MiB |
| Duelo | Quest 2 — 72 Hz | 72 FPS mínimos | 500.000 | 150 | 256 MiB |
| Duelo | Quest 3 — 72 Hz | 72 FPS mínimos | 900.000 | 250 | 384 MiB |
| Duelo | Quest 3 — 90 Hz | 90 FPS desejáveis | 720.000 | 200 | 384 MiB |
| Clínica | Quest 2 — 72 Hz | 72 FPS mínimos | 450.000 | 120 | 256 MiB |
| Clínica | Quest 3 — 72 Hz | 72 FPS mínimos | 800.000 | 220 | 384 MiB |
| Clínica | Quest 3 — 90 Hz | 90 FPS desejáveis | 640.000 | 176 | 384 MiB |

Os limites de cena incluem ambiente, anatomia, personagens, controladores e painéis. Os painéis que convertem HTML em textura consomem memória adicional, que não aparece nos GLBs. Modelos repetidos na cena aumentam os triângulos e, sem instanciação, as chamadas de desenho.

O VRMed2 atual deixa intencionalmente o dispositivo controlar a frequência, pois comentários em `components/arena/ArenaScene.tsx` registram falhas no Quest 2 ao solicitar outra taxa. Portanto, medir a frequência efetiva antes de avaliar os resultados e **não forçar 90 Hz** sem testar novamente a abertura da sessão.

## 3. Método de medição e classificação

- **Triângulos (fato):** soma das primitivas triangulares da cena padrão de cada GLB, contando instâncias de nós.
- **Primitivas (fato):** usadas como aproximação do mínimo de chamadas de desenho do modelo. Não são chamadas de desenho medidas; materiais com múltiplas passagens, sombras e ausência de renderização em múltiplas vistas podem aumentá-las.
- **Texturas (fato):** número e resolução das imagens distintas dentro do arquivo. Cópias binárias idênticas no mesmo GLB foram contadas uma vez. Não há deduplicação entre GLBs diferentes.
- **RGBA8 (estimativa):** 4 bytes por pixel, somando cada nível de mipmap até 1×1.
- **KTX2 ETC1S (estimativa hipotética):** transcodificação para ETC2, com 8 bytes por bloco 4×4; imagens que declaram canal alfa usam 16 bytes por bloco. Um canal alfa declarado pode estar totalmente opaco, portanto essa estimativa pode ser conservadora.
- **KTX2 UASTC (estimativa hipotética):** transcodificação para ASTC 4×4, com 16 bytes por bloco 4×4.
- Esses formatos de destino foram conferidos em `node_modules/three/examples/jsm/loaders/KTX2Loader.js` do VRMed2. Supõe-se suporte da GPU e mipmaps (níveis reduzidos de textura) completos. Sem formato comprimido disponível, o Three.js pode usar RGBA32, eliminando a economia.
- Nenhuma textura foi convertida nesta auditoria. Atualmente não há modelos KTX2 no VRMed2.
- As estimativas não incluem geometria, buffers de tela, painéis, alinhamento do controlador de dispositivo nem picos temporários durante o carregamento. Diferenças pequenas em relação ao diagnóstico anterior vêm da soma exata dos mipmaps (níveis reduzidos de textura), no lugar do fator aproximado de 4/3.

**Classificação proposta por modelo**, considerando o estado atual das texturas. **Excede** se qualquer métrica ultrapassar o limite máximo; **Atenção** se pelo menos uma ficar acima da faixa confortável; **OK** caso contrário.

| Dispositivo e frequência | OK: triângulos / primitivas / texturas | Atenção até: triângulos / primitivas / texturas | Excede acima de |
|---|---|---|---|
| Quest 2 — 72 Hz | ≤ 100.000 / ≤ 20 / ≤ 64 MiB | ≤ 250.000 / ≤ 40 / ≤ 128 MiB | 250.000 triângulos, 40 primitivas ou 128 MiB |
| Quest 3 — 72 Hz | ≤ 200.000 / ≤ 30 / ≤ 128 MiB | ≤ 450.000 / ≤ 60 / ≤ 256 MiB | 450.000 triângulos, 60 primitivas ou 256 MiB |
| Quest 3 — 90 Hz | ≤ 160.000 / ≤ 24 / ≤ 128 MiB | ≤ 360.000 / ≤ 48 / ≤ 256 MiB | 360.000 triângulos, 48 primitivas ou 256 MiB |

No Quest 3 a 90 Hz, os limites por modelo para triângulos e primitivas também foram reduzidos em 20%, arredondando para baixo. A memória de texturas foi mantida.

**Excede no Quest 2 ou no Quest 3 a 72 Hz** indica necessidade de correção para atender à meta mínima. **Excede somente no Quest 3 a 90 Hz** indica risco para a meta desejável, sem significar reprovação no mínimo de 72 FPS. Um modelo **OK** isoladamente ainda pode fazer a cena exceder quando combinado com outros. Validar também a soma da cena com o manifesto descrito no final.

## 4. Inventário de todos os GLBs em public/

**Fatos:** 76 GLBs, 292,15 MB; 41 com Draco e 35 sem Draco.

- **Quest 2 a 72 Hz:** 48 OK, 12 Atenção, 16 Excede.
- **Quest 3 a 72 Hz:** 59 OK, 5 Atenção, 12 Excede.
- **Quest 3 a 90 Hz:** 57 OK, 6 Atenção, 13 Excede.

Caminhos relativos a `public/`. Memória em MiB: **estimativa**. Na coluna de texturas, `8× 2048×2048` significa oito imagens dessa resolução.

| # | Modelo | Triângulos | Primitivas | Texturas e resolução | RGBA8 | KTX2 ETC1S | KTX2 UASTC | Draco | Quest 2 — 72 Hz | Quest 3 — 72 Hz | Quest 3 — 90 Hz |
|---:|---|---:|---:|---|---:|---:|---:|---|---|---|---|
| 1 | `models/healthy/cerebro.glb` | 2.424 | 1 | 3: 2× 1024×1024, 512×512 | 12,0 | 1,7 | 3,0 | Sim | OK | OK | OK |
| 2 | `models/healthy/coracao.glb` | 11.280 | 1 | 3: 3× 2048×2048 | 64,0 | 8,0 | 16,0 | Sim | OK | OK | OK |
| 3 | `models/healthy/estomago.glb` | 11.619 | 1 | 4: 4× 2048×2048 | 85,3 | 13,3 | 21,3 | Sim | Atenção | OK | OK |
| 4 | `models/healthy/figado.glb` | 60.369 | 26 | 0 | 0,0 | 0,0 | 0,0 | Sim | Atenção | OK | Atenção |
| 5 | `models/healthy/pulmao.glb` | 31.986 | 2 | 8: 8× 2048×2048 | 170,7 | 26,7 | 42,7 | Sim | Excede | Atenção | Atenção |
| 6 | `models/healthy/rim.glb` | 122.828 | 12 | 0 | 0,0 | 0,0 | 0,0 | Sim | Atenção | OK | OK |
| 7 | `models/hospital/cadeira-rodas.glb` | 8.386 | 1 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Sim | OK | OK | OK |
| 8 | `models/hospital/cortina-monitor.glb` | 8.812 | 30 | 6: 6× 1024×1024 | 32,0 | 4,7 | 8,0 | Sim | Atenção | OK | Atenção |
| 9 | `models/hospital/monitor-hr.glb` | 1.180 | 2 | 4: 4× 1024×1024 | 21,3 | 2,7 | 5,3 | Sim | OK | OK | OK |
| 10 | `models/hospital/props-medicos.glb` | 35.941 | 3 | 6: 6× 1024×1024 | 32,0 | 4,0 | 8,0 | Sim | OK | OK | OK |
| 11 | `models/hospital/trolley.glb` | 9.592 | 1 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Sim | OK | OK | OK |
| 12 | `models/hospital/ultrassom.glb` | 35.629 | 6 | 18: 18× 1024×1024 | 96,0 | 12,0 | 24,0 | Sim | Atenção | OK | OK |
| 13 | `models/organs/cranio.glb` | 1.126.158 | 25 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Excede | Excede |
| 14 | `models/organs/inner_ear.glb` | 9.060 | 10 | 9: 9× 1024×1024 | 48,0 | 8,7 | 12,0 | Sim | OK | OK | OK |
| 15 | `models/organs/larynx.glb` | 18.217 | 20 | 0 | 0,0 | 0,0 | 0,0 | Sim | OK | OK | OK |
| 16 | `models/organs/larynx_muscles.glb` | 247.871 | 10 | 15: 15× 2048×2048 | 320,0 | 40,0 | 80,0 | Sim | Excede | Excede | Excede |
| 17 | `models/organs/parapharyngeal.glb` | 393.205 | 21 | 27: 27× 2048×2048 | 576,0 | 72,0 | 144,0 | Sim | Excede | Excede | Excede |
| 18 | `models/organs/pelvis_ligaments.glb` | 486.066 | 64 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Excede | Excede |
| 19 | `models/organs/pharynx.glb` | 414.988 | 26 | 27: 27× 2048×2048 | 576,0 | 72,0 | 144,0 | Sim | Excede | Excede | Excede |
| 20 | `models/pathological/figado.glb` | 2.070 | 3 | 6: 6× 2048×2048 | 128,0 | 16,0 | 32,0 | Sim | Atenção | OK | OK |
| 21 | `models/pathological/rim.glb` | 1.425.568 | 11 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Excede | Excede |
| 22 | `models/props/arena-medica-revisao.glb` | 94.040 | 13 | 5: 2048×1024, 4× 256×256 | 12,0 | 1,5 | 3,0 | Não | OK | OK | OK |
| 23 | `models/props/bancada-arena.glb` | 1.728 | 5 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 24 | `models/props/cadeira.glb` | 1.234 | 1 | 3: 3× 2048×2048 | 64,0 | 8,0 | 16,0 | Sim | OK | OK | OK |
| 25 | `models/props/cenario-duelo.glb` | 17.204 | 36 | 1: 2048×2048 | 21,3 | 2,7 | 5,3 | Sim | Atenção | Atenção | Atenção |
| 26 | `models/props/dr-caloni-arena.glb` | 45.000 | 1 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Sim | OK | OK | OK |
| 27 | `models/props/dr-caloni.glb` | 1.931.304 | 1 | 3: 8192×8192, 2× 4096×4096 | 512,0 | 64,0 | 128,0 | Não | Excede | Excede | Excede |
| 28 | `models/props/dr-chefe-arena.glb` | 45.000 | 1 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Sim | OK | OK | OK |
| 29 | `models/props/dr-chefe.glb` | 1.954.070 | 1 | 3: 3× 4096×4096 | 256,0 | 32,0 | 64,0 | Não | Excede | Excede | Excede |
| 30 | `models/props/dra-reis-arena.glb` | 44.999 | 1 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Sim | OK | OK | OK |
| 31 | `models/props/dra-reis.glb` | 1.939.470 | 1 | 3: 3× 4096×4096 | 256,0 | 32,0 | 64,0 | Não | Excede | Excede | Excede |
| 32 | `models/props/entorno-arena-acabado.glb` | 19.400 | 8 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 33 | `models/props/entorno-arena-direcao.glb` | 32.628 | 8 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 34 | `models/props/entorno-arena.glb` | 19.388 | 8 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 35 | `models/props/escola-medicina-acabada.glb` | 21.694 | 11 | 1: 128×128 | 0,1 | 0,0 | 0,0 | Não | OK | OK | OK |
| 36 | `models/props/escola-medicina-direcao.glb` | 38.366 | 11 | 1: 128×128 | 0,1 | 0,0 | 0,0 | Não | OK | OK | OK |
| 37 | `models/props/escola-medicina-revisao.glb` | 63.376 | 19 | 5: 2048×2048, 3× 512×512, 256×256 | 25,7 | 3,2 | 6,4 | Não | OK | OK | OK |
| 38 | `models/props/escola-medicina.glb` | 21.694 | 11 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 39 | `models/props/esqueleto-estudo.glb` | 158.090 | 3 | 0 | 0,0 | 0,0 | 0,0 | Sim | Atenção | OK | OK |
| 40 | `models/props/livro.glb` | 96 | 1 | 3: 3× 2048×2048 | 64,0 | 8,0 | 16,0 | Sim | OK | OK | OK |
| 41 | `models/props/mesa.glb` | 1.900 | 1 | 3: 3× 2048×2048 | 64,0 | 8,0 | 16,0 | Sim | OK | OK | OK |
| 42 | `models/props/monitor-estudos-revisao.glb` | 4.136 | 3 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 43 | `models/props/monitor.glb` | 177 | 8 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 44 | `models/props/piso-arena-revisao.glb` | 2 | 1 | 1: 512×512 | 1,3 | 0,2 | 0,3 | Não | OK | OK | OK |
| 45 | `models/props/piso-escola-acabado.glb` | 2 | 1 | 1: 512×512 | 1,3 | 0,2 | 0,3 | Não | OK | OK | OK |
| 46 | `models/props/piso-escola-direcao.glb` | 2 | 1 | 1: 512×512 | 1,3 | 0,2 | 0,3 | Não | OK | OK | OK |
| 47 | `models/props/piso-escola-revisao.glb` | 2 | 1 | 1: 512×512 | 1,3 | 0,2 | 0,3 | Não | OK | OK | OK |
| 48 | `models/props/piso-hospital-acabado.glb` | 2 | 1 | 1: 512×512 | 1,3 | 0,2 | 0,3 | Não | OK | OK | OK |
| 49 | `models/props/piso-hospital-direcao.glb` | 2 | 1 | 1: 512×512 | 1,3 | 0,2 | 0,3 | Não | OK | OK | OK |
| 50 | `models/props/radio.glb` | 18.249 | 2 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Sim | OK | OK | OK |
| 51 | `models/props/retaguarda-arena-acabada.glb` | 20.327 | 8 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 52 | `models/props/retaguarda-arena.glb` | 18.423 | 8 | 0 | 0,0 | 0,0 | 0,0 | Não | OK | OK | OK |
| 53 | `models/props/sala-estudos-revisao.glb` | 49.416 | 13 | 3: 2048×2048, 512×512, 256×256 | 23,0 | 2,9 | 5,8 | Não | OK | OK | OK |
| 54 | `models/props/sinalizacao-escola.glb` | 1.862 | 3 | 1: 2048×512 | 5,3 | 0,7 | 1,3 | Não | OK | OK | OK |
| 55 | `models/props/sinalizacao-hospital.glb` | 2.288 | 3 | 1: 2048×1024 | 10,7 | 1,3 | 2,7 | Não | OK | OK | OK |
| 56 | `models/props/teclado-mouse.glb` | 9.606 | 1 | 3: 3× 2048×2048 | 64,0 | 8,0 | 16,0 | Sim | OK | OK | OK |
| 57 | `models/systems/angiology.glb` | 610.492 | 6 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Excede | Excede |
| 58 | `models/systems/arthrology.glb` | 378.089 | 18 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Atenção | Excede |
| 59 | `models/systems/muscular_insertions.glb` | 322.232 | 14 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Atenção | Atenção |
| 60 | `models/systems/myology.glb` | 981.955 | 23 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Excede | Excede |
| 61 | `models/systems/neurology.glb` | 537.436 | 35 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Excede | Excede |
| 62 | `models/systems/splanchnology.glb` | 303.290 | 26 | 0 | 0,0 | 0,0 | 0,0 | Sim | Excede | Atenção | Atenção |
| 63 | `pacientes/cta-cardio.glb` | 149.674 | 21 | 0 | 0,0 | 0,0 | 0,0 | Sim | Atenção | OK | OK |
| 64 | `pacientes/torax-alta-mapa.glb` | 31.986 | 2 | 6: 6× 2048×2048 | 128,0 | 16,0 | 32,0 | Sim | Atenção | OK | OK |
| 65 | `pacientes/torax-alta.glb` | 139.974 | 6 | 0 | 0,0 | 0,0 | 0,0 | Sim | Atenção | OK | OK |
| 66 | `pacientes/torax-completo.glb` | 120.524 | 6 | 0 | 0,0 | 0,0 | 0,0 | Sim | Atenção | OK | OK |
| 67 | `webxr-profiles/generic-trigger/left.glb` | 3.814 | 3 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Não | OK | OK | OK |
| 68 | `webxr-profiles/generic-trigger/right.glb` | 3.814 | 3 | 3: 3× 1024×1024 | 16,0 | 2,0 | 4,0 | Não | OK | OK | OK |
| 69 | `webxr-profiles/meta-quest-touch-plus/left.glb` | 4.470 | 6 | 1: 2048×2048 | 21,3 | 5,3 | 5,3 | Não | OK | OK | OK |
| 70 | `webxr-profiles/meta-quest-touch-plus/right.glb` | 4.470 | 6 | 1: 2048×2048 | 21,3 | 5,3 | 5,3 | Não | OK | OK | OK |
| 71 | `webxr-profiles/meta-quest-touch-plus-v2/left.glb` | 4.470 | 6 | 2: 2× 512×512 | 2,7 | 0,5 | 0,7 | Não | OK | OK | OK |
| 72 | `webxr-profiles/meta-quest-touch-plus-v2/right.glb` | 4.470 | 6 | 2: 2× 512×512 | 2,7 | 0,5 | 0,7 | Não | OK | OK | OK |
| 73 | `webxr-profiles/meta-quest-touch-pro/left.glb` | 4.106 | 6 | 1: 512×512 | 1,3 | 0,3 | 0,3 | Não | OK | OK | OK |
| 74 | `webxr-profiles/meta-quest-touch-pro/right.glb` | 4.106 | 6 | 1: 512×512 | 1,3 | 0,3 | 0,3 | Não | OK | OK | OK |
| 75 | `webxr-profiles/oculus-touch-v3/left.glb` | 5.831 | 6 | 2: 2× 512×512 | 2,7 | 0,3 | 0,7 | Não | OK | OK | OK |
| 76 | `webxr-profiles/oculus-touch-v3/right.glb` | 5.831 | 6 | 2: 2× 512×512 | 2,7 | 0,3 | 0,7 | Não | OK | OK | OK |

## 5. Metas de redução para os modelos que excedem

**Suposição:** produzir uma única versão compatível com Quest 2 a 72 Hz, que também funcionará no Quest 3 a 72 e 90 Hz. As metas buscam a faixa **OK do Quest 2**: até 100.000 triângulos, até 20 primitivas e até 64 MiB de texturas. Para personagens originais, a ação preferida é retirá-los de `public/` e manter as variantes `*-arena.glb`, que já têm cerca de 45.000 triângulos.

A coluna de textura indica o lado máximo proposto. Proporções devem ser preservadas, e dimensões que não precisarem de redução podem ser mantidas. As estimativas finais usam **UASTC**, mais conservador que ETC1S para a maioria dos mapas. Usar ETC1S para cor e UASTC para normais quando a qualidade exigir.

| Modelo | Excede em | Triângulos atuais → alvo | Resolução máxima atual → alvo | Primitivas atuais → alvo | Texturas após meta, UASTC (MiB) |
|---|---|---:|---|---:|---:|
| `models/healthy/pulmao.glb` | Quest 2 — 72 Hz | 31.986 → 31.986 | 2048 → 1024 px | 2 → 2 | 10,7 |
| `models/organs/cranio.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 1.126.158 → 100.000 | Sem textura → sem textura | 25 → 20 | 0,0 |
| `models/organs/larynx_muscles.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 247.871 → 100.000 | 2048 → 1024 px | 10 → 10 | 20,0 |
| `models/organs/parapharyngeal.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 393.205 → 100.000 | 2048 → 1024 px | 21 → 20 | 36,0 |
| `models/organs/pelvis_ligaments.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 486.066 → 100.000 | Sem textura → sem textura | 64 → 20 | 0,0 |
| `models/organs/pharynx.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 414.988 → 100.000 | 2048 → 1024 px | 26 → 20 | 36,0 |
| `models/pathological/rim.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 1.425.568 → 100.000 | Sem textura → sem textura | 11 → 11 | 0,0 |
| `models/props/dr-caloni.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 1.931.304 → 45.000 (usar variante arena) | 8192 → 1024 px | 1 → 1 | 4,0 |
| `models/props/dr-chefe.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 1.954.070 → 45.000 (usar variante arena) | 4096 → 1024 px | 1 → 1 | 4,0 |
| `models/props/dra-reis.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 1.939.470 → 45.000 (usar variante arena) | 4096 → 1024 px | 1 → 1 | 4,0 |
| `models/systems/angiology.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 610.492 → 100.000 | Sem textura → sem textura | 6 → 6 | 0,0 |
| `models/systems/arthrology.glb` | Quest 2 — 72 Hz<br>Quest 3 — 90 Hz | 378.089 → 100.000 | Sem textura → sem textura | 18 → 18 | 0,0 |
| `models/systems/muscular_insertions.glb` | Quest 2 — 72 Hz | 322.232 → 100.000 | Sem textura → sem textura | 14 → 14 | 0,0 |
| `models/systems/myology.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 981.955 → 100.000 | Sem textura → sem textura | 23 → 20 | 0,0 |
| `models/systems/neurology.glb` | Quest 2 — 72 Hz<br>Quest 3 — 72 Hz<br>Quest 3 — 90 Hz | 537.436 → 100.000 | Sem textura → sem textura | 35 → 20 | 0,0 |
| `models/systems/splanchnology.glb` | Quest 2 — 72 Hz | 303.290 → 100.000 | Sem textura → sem textura | 26 → 20 | 0,0 |

Ao unir primitivas, preservar a separação das estruturas anatômicas que o aluno precisa selecionar. Antes de reduzir anatomia, revisar visualmente a fidelidade médica. Conferir as licenças dos modelos antes de produzir e distribuir versões modificadas.

**Observação sobre o pulmão:** `models/healthy/pulmao.glb` tem 31.986 triângulos e suas texturas estimam **170,7 MiB** em RGBA8. Esse modelo **excede o limite do Quest 2 a 72 Hz** e fica em **Atenção no Quest 3 a 72 Hz e a 90 Hz** por causa das texturas. A conversão para KTX2 estimaria **26,7 MiB** em ETC1S ou **42,7 MiB** em UASTC, mantendo a resolução. Recomenda-se convertê-lo por ser um modelo central.

Os três personagens originais de `public/models/props/` continuam no diretório público. Na auditoria anterior, não foi encontrado carregamento desses três arquivos no código da aplicação.

## 6. Orçamento automático

Script criado e executado fora do repositório: **`/workspace/vrmed-auditoria/scripts/verificar-orcamento-quest.py`**. Usa apenas a biblioteca padrão do Python 3. Não há exceções silenciosas: arquivos inválidos ou imagens desconhecidas também fazem a verificação falhar. Por padrão, verifica os três casos: Quest 2 a 72 Hz, Quest 3 a 72 Hz e Quest 3 a 90 Hz. Por padrão, o excesso no Quest 2 ou no Quest 3 a 72 Hz bloqueia a compilação. O excesso no Quest 3 a 90 Hz é informado, mas não bloqueia, porque 90 FPS são desejáveis. Para bloquear também nesse caso, executar especificamente com `--dispositivo quest3 --frequencia 90`.

```bash
# Relatório, sem bloquear por excesso
python3 /workspace/vrmed-auditoria/scripts/verificar-orcamento-quest.py \
  --raiz /workspace/vrmed-auditoria/repositorios/VRMed2 --relatorio

# Verificação bloqueante dos três casos
python3 /workspace/vrmed-auditoria/scripts/verificar-orcamento-quest.py \
  --raiz /workspace/vrmed-auditoria/repositorios/VRMed2

# Verificação de um caso específico
python3 /workspace/vrmed-auditoria/scripts/verificar-orcamento-quest.py \
  --raiz /workspace/vrmed-auditoria/repositorios/VRMed2 --dispositivo quest3 --frequencia 90
```

**Resultado da execução:** o modo bloqueante terminou com código **1**, pois há modelos acima do limite. O inventário coincide em triângulos e primitivas com a extração independente do diagnóstico anterior, nos 76 arquivos.

### Integração proposta no VRMed2

1. Copiar o script para `scripts/verificar-orcamento-quest.py` em uma alteração futura aprovada.
2. No CI, executar primeiro em modo `--relatorio` durante a otimização. Depois, torná-lo obrigatório. Não adicionar como bloqueio imediato sem corrigir os recursos 3D, pois **a compilação atual passaria a falhar**.
3. Alterar a seção `scripts` do `package.json`:

```json
{
  "prebuild": "python3 scripts/verificar-orcamento-quest.py --raiz ."
}
```

O npm executa `prebuild` automaticamente antes de `npm run build`.

4. O Dockerfile usa `node:22-bookworm-slim`, que normalmente não inclui Python. No estágio de compilação, instalar Python 3 ou executar a verificação como uma etapa separada do CI antes do Docker. Outra opção é converter o script para Node.js, mantendo a mesma lógica.
5. Para verificar cenas completas, passar `--cenas caminho/cenas.json`. O script aplica o mesmo manifesto aos casos selecionados. Exemplo:

```json
{
  "cenas": [
    {
      "nome": "visualizador-pulmao",
      "tipo": "visualizador",
      "modelos": [
        "public/models/healthy/pulmao.glb"
      ],
      "triangulosAdicionais": 0,
      "chamadasDesenhoAdicionais": 20,
      "texturasAdicionaisMiB": 16
    }
  ]
}
```

Os valores adicionais desse exemplo são **suposições** e devem ser substituídos por medições. O manifesto precisa ser mantido em sincronia com as cenas reais; o script não descobre sozinho quais modelos cada página carrega.

### Medição no aparelho

Depois de otimizar, medir em cada cena no Quest 2 e no Quest 3: tempo até a cena ficar utilizável, frequência efetiva, duração dos quadros, `renderer.info.render.calls`, `renderer.info.render.triangles` e `renderer.info.memory`. Repetir trocas de modelo e entradas e saídas de VR para detectar retenção de memória.

Aprovar a cena somente se o teste sustentar **pelo menos 72 FPS** no aparelho-alvo. Registrar separadamente se o Quest 3 também sustenta os **90 FPS desejáveis**. Não aprovar a cena apenas com base na média de toda a sessão: observar também quedas durante a interação. A duração do teste e a tolerância a quadros perdidos ainda precisam ser definidas pela equipe.
