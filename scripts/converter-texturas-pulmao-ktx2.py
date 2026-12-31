#!/usr/bin/env python3
"""Converte as texturas WebP do pulmão saudável para KTX2/Basis.

Só altera public/models/healthy/pulmao.glb, e somente se a licença nos
metadados for CC-BY-4.0 (sem NC nem ND). A malha Draco é preservada byte a
byte: o script troca apenas as imagens e as extensões de textura.

Critério adotado depois da comparação de variantes:
- baseColor, metallicRoughness/occlusion e specular: ETC1S, 2048
- normal: UASTC com zstd e RDO, reduzido para 1024
Essa combinação ficou abaixo de 5 MB e de 45 MiB. As variantes com normal
UASTC em 2048 ficaram entre 8,70 MB e 14,51 MB.

Dependências externas: ffmpeg (WebP → PNG) e toktx do KTX-Software.
O arquivo original deve ser guardado antes, por exemplo em
modelos-originais/healthy/pulmao.glb.
"""
from __future__ import annotations

import argparse
import json
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

JSON_CHUNK = 0x4E4F534A
BIN_CHUNK = 0x004E4942
ALINHAMENTO = 4

# Índice da imagem no GLB original → papel, codec e função de transferência.
# Os papéis saíram dos materiais thairoid01lungh_part01/part02.
MAPAS = {
    0: {"papel": "baseColor", "codec": "etc1s", "oetf": "srgb", "lado": 2048},
    1: {"papel": "metallicRoughness+occlusion", "codec": "etc1s", "oetf": "linear", "lado": 2048},
    2: {"papel": "normal", "codec": "uastc", "oetf": "linear", "lado": 1024},
    3: {"papel": "specular", "codec": "etc1s", "oetf": "linear", "lado": 2048},
    4: {"papel": "baseColor", "codec": "etc1s", "oetf": "srgb", "lado": 2048},
    5: {"papel": "metallicRoughness+occlusion", "codec": "etc1s", "oetf": "linear", "lado": 2048},
    6: {"papel": "normal", "codec": "uastc", "oetf": "linear", "lado": 1024},
    7: {"papel": "specular", "codec": "etc1s", "oetf": "linear", "lado": 2048},
}

MODIFICACAO = (
    "Texturas convertidas de WebP para KTX2/Basis: ETC1S em 2048 nos mapas de "
    "cor, metallicRoughness, occlusion e specular; UASTC com zstd e RDO nos "
    "mapas de normal, reduzidos para 1024. Malha com Draco preservada."
)


def ler_glb(caminho: Path) -> tuple[dict, bytes]:
    dados = caminho.read_bytes()
    if len(dados) < 20 or dados[:4] != b"glTF" or struct.unpack("<I", dados[4:8])[0] != 2:
        raise SystemExit(f"GLB 2.0 inválido: {caminho}")
    json_doc = None
    binario = b""
    offset = 12
    while offset + 8 <= len(dados):
        tamanho, tipo = struct.unpack("<II", dados[offset : offset + 8])
        offset += 8
        bloco = dados[offset : offset + tamanho]
        offset += tamanho
        if tipo == JSON_CHUNK:
            json_doc = json.loads(bloco)
        elif tipo == BIN_CHUNK:
            binario = bloco
    if json_doc is None:
        raise SystemExit("GLB sem chunk JSON.")
    return json_doc, binario


def alinhar(n: int) -> int:
    return (n + ALINHAMENTO - 1) & ~(ALINHAMENTO - 1)


def escrever_glb(caminho: Path, json_doc: dict, binario: bytes) -> None:
    json_bytes = json.dumps(json_doc, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    json_bytes += b" " * (alinhar(len(json_bytes)) - len(json_bytes))
    binario_alinhado = binario + b"\x00" * (alinhar(len(binario)) - len(binario))
    tamanho_total = 12 + 8 + len(json_bytes) + 8 + len(binario_alinhado)
    with caminho.open("wb") as saida:
        saida.write(b"glTF")
        saida.write(struct.pack("<II", 2, tamanho_total))
        saida.write(struct.pack("<II", len(json_bytes), JSON_CHUNK))
        saida.write(json_bytes)
        saida.write(struct.pack("<II", len(binario_alinhado), BIN_CHUNK))
        saida.write(binario_alinhado)


def licenca_permite_derivacao(json_doc: dict) -> str:
    extras = (json_doc.get("asset") or {}).get("extras") or {}
    licenca = str(extras.get("license") or "")
    texto = licenca.upper()
    if "CC-BY-4.0" not in texto and "CC BY 4.0" not in texto:
        raise SystemExit(f"Licença não é CC-BY-4.0: {licenca!r}")
    if "NC" in texto.split("CC-BY-4.0")[0] or "-NC-" in texto or "BY-NC" in texto:
        raise SystemExit(f"Licença não comercial; conversão recusada: {licenca!r}")
    if "-ND" in texto or "BY-ND" in texto or "ND-4.0" in texto:
        raise SystemExit(f"Licença proíbe derivações; conversão recusada: {licenca!r}")
    return licenca


def exigir_ferramenta(nome: str) -> str:
    caminho = shutil.which(nome)
    if not caminho:
        raise SystemExit(f"Ferramenta obrigatória não encontrada no PATH: {nome}")
    return caminho


def webp_para_png(ffmpeg: str, origem: Path, destino: Path) -> None:
    subprocess.run(
        [ffmpeg, "-y", "-i", str(origem), "-frames:v", "1", "-update", "1", str(destino)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )


def redimensionar_png(ffmpeg: str, origem: Path, destino: Path, lado: int) -> None:
    subprocess.run(
        [
            ffmpeg, "-y", "-i", str(origem),
            "-vf", f"scale={lado}:{lado}:flags=lanczos",
            "-frames:v", "1", "-update", "1", str(destino),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )


def png_para_ktx2(toktx: str, origem: Path, destino: Path, codec: str, oetf: str) -> None:
    comando = [
        toktx,
        "--t2",
        "--encode",
        codec,
        "--genmipmap",
        "--assign_oetf",
        oetf,
        "--assign_primaries",
        "bt709",
    ]
    if codec == "etc1s":
        comando += ["--clevel", "2", "--qlevel", "192"]
    elif codec == "uastc":
        # RDO 0,5 preserva melhor o relevo das normais e ainda reduz o arquivo.
        comando += ["--uastc_quality", "2", "--zcmp", "18", "--uastc_rdo_l", "0.5"]
    else:
        raise SystemExit(f"Codec desconhecido: {codec}")
    comando += [str(destino), str(origem)]
    subprocess.run(comando, check=True)


def converter(origem: Path, destino: Path) -> None:
    ffmpeg = exigir_ferramenta("ffmpeg")
    toktx = exigir_ferramenta("toktx")
    json_doc, binario = ler_glb(origem)
    licenca = licenca_permite_derivacao(json_doc)
    imagens = json_doc.get("images") or []
    if len(imagens) != 8:
        raise SystemExit(f"Esperava 8 imagens no pulmão, encontrei {len(imagens)}.")

    with tempfile.TemporaryDirectory(prefix="pulmao-ktx2-") as tmp:
        tmp_path = Path(tmp)
        ktx2_por_imagem: dict[int, bytes] = {}
        for indice, imagem in enumerate(imagens):
            if imagem.get("mimeType") != "image/webp" or "bufferView" not in imagem:
                raise SystemExit(f"Imagem {indice} não é WebP embutido.")
            visao = json_doc["bufferViews"][imagem["bufferView"]]
            inicio = visao.get("byteOffset", 0)
            webp = binario[inicio : inicio + visao["byteLength"]]
            webp_path = tmp_path / f"mapa-{indice}.webp"
            png_path = tmp_path / f"mapa-{indice}.png"
            ktx_path = tmp_path / f"mapa-{indice}.ktx2"
            webp_path.write_bytes(webp)
            webp_para_png(ffmpeg, webp_path, png_path)
            meta = MAPAS[indice]
            origem_ktx = png_path
            if meta["lado"] != 2048:
                origem_ktx = tmp_path / f"mapa-{indice}-{meta['lado']}.png"
                redimensionar_png(ffmpeg, png_path, origem_ktx, meta["lado"])
            print(
                f"Convertendo imagem {indice} ({meta['papel']}, {meta['lado']} px) "
                f"para {meta['codec'].upper()}…"
            )
            png_para_ktx2(toktx, origem_ktx, ktx_path, meta["codec"], meta["oetf"])
            ktx2_por_imagem[indice] = ktx_path.read_bytes()
            if ktx2_por_imagem[indice][:12] != b"\xabKTX 20\xbb\r\n\x1a\n":
                raise SystemExit(f"Saída KTX2 inválida na imagem {indice}.")

    visoes_imagem = {imagem["bufferView"] for imagem in imagens}
    novo_binario = bytearray()
    novas_visoes = []
    mapa_visao: dict[int, int] = {}

    def acrescentar(blob: bytes) -> tuple[int, int]:
        while len(novo_binario) % ALINHAMENTO:
            novo_binario.append(0)
        offset = len(novo_binario)
        novo_binario.extend(blob)
        return offset, len(blob)

    for indice, visao in enumerate(json_doc["bufferViews"]):
        if indice in visoes_imagem:
            continue
        inicio = visao.get("byteOffset", 0)
        blob = binario[inicio : inicio + visao["byteLength"]]
        offset, tamanho = acrescentar(blob)
        nova = dict(visao)
        nova["byteOffset"] = offset
        nova["byteLength"] = tamanho
        nova["buffer"] = 0
        mapa_visao[indice] = len(novas_visoes)
        novas_visoes.append(nova)

    for indice, imagem in enumerate(imagens):
        offset, tamanho = acrescentar(ktx2_por_imagem[indice])
        mapa_visao[imagem["bufferView"]] = len(novas_visoes)
        novas_visoes.append({"buffer": 0, "byteOffset": offset, "byteLength": tamanho})
        imagem["mimeType"] = "image/ktx2"
        imagem["bufferView"] = mapa_visao[imagem["bufferView"]]
        imagem.pop("uri", None)

    for accessor in json_doc.get("accessors") or []:
        if "bufferView" in accessor:
            accessor["bufferView"] = mapa_visao[accessor["bufferView"]]
        sparse = accessor.get("sparse")
        if sparse:
            sparse["indices"]["bufferView"] = mapa_visao[sparse["indices"]["bufferView"]]
            sparse["values"]["bufferView"] = mapa_visao[sparse["values"]["bufferView"]]

    for malha in json_doc.get("meshes") or []:
        for primitiva in malha.get("primitives") or []:
            draco = (primitiva.get("extensions") or {}).get("KHR_draco_mesh_compression")
            if draco and "bufferView" in draco:
                draco["bufferView"] = mapa_visao[draco["bufferView"]]

    for textura in json_doc.get("textures") or []:
        extensoes = textura.setdefault("extensions", {})
        webp = extensoes.pop("EXT_texture_webp", None)
        fonte = None
        if webp and "source" in webp:
            fonte = webp["source"]
        elif "source" in textura:
            fonte = textura.pop("source")
        if fonte is None:
            raise SystemExit(f"Textura sem fonte: {textura}")
        extensoes["KHR_texture_basisu"] = {"source": fonte}
        if not extensoes:
            textura.pop("extensions", None)

    usadas = [ext for ext in json_doc.get("extensionsUsed") or [] if ext != "EXT_texture_webp"]
    if "KHR_texture_basisu" not in usadas:
        usadas.append("KHR_texture_basisu")
    json_doc["extensionsUsed"] = usadas

    requeridas = [ext for ext in json_doc.get("extensionsRequired") or [] if ext != "EXT_texture_webp"]
    if "KHR_texture_basisu" not in requeridas:
        requeridas.append("KHR_texture_basisu")
    json_doc["extensionsRequired"] = requeridas

    json_doc["bufferViews"] = novas_visoes
    json_doc["buffers"] = [{"byteLength": len(novo_binario)}]

    extras = json_doc.setdefault("asset", {}).setdefault("extras", {})
    extras["modification"] = MODIFICACAO
    extras["license"] = licenca

    escrever_glb(destino, json_doc, bytes(novo_binario))
    print(f"Gravado {destino} ({destino.stat().st_size} bytes).")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--origem",
        default="modelos-originais/healthy/pulmao.glb",
        help="GLB original com texturas WebP",
    )
    parser.add_argument(
        "--destino",
        default="public/models/healthy/pulmao.glb",
        help="GLB de saída com texturas KTX2",
    )
    args = parser.parse_args()
    origem = Path(args.origem)
    destino = Path(args.destino)
    if not origem.is_file():
        raise SystemExit(f"Arquivo de origem não encontrado: {origem}")
    converter(origem, destino)
    return 0


if __name__ == "__main__":
    sys.exit(main())
