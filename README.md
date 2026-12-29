# Áudio do guia IA sem mágica

Os 17 capítulos do guia [IA sem mágica](https://efrem.io/ia/) em MP3, em português do Brasil e em inglês. **A voz é sintética**, não é a do autor. As referências, as notas e os experimentos ficam no texto.

*Audio of the guide [AI Without the Magic](https://efrem.io/ai/), 17 chapters in Brazilian Portuguese and in English. **The voice is synthetic**, not the author's.*

| Caminho | O que é |
|---|---|
| `pt/`, `en/` | Um MP3 por capítulo, com marcas para pular de uma parte a outra. |
| `index.html` | Página para ouvir ou baixar. Gerada, não edite à mão. |
| `dados.json` | Título, duração e partes de cada capítulo. |
| `gerar.py` | Monta o `index.html` e, se receber um caminho, os dados do tocador do site. |
| `roteiros/` | O texto como ele é lido em voz alta e a lista de pronúncias. |
| `sincronia/` | O segundo em que começa cada trecho e cada frase, para a página do guia marcar o texto enquanto toca. |
| `previa/` | Cópia do guia para teste, fora das buscas. Sai quando a versão nova for ao ar. |

## Trocar o áudio de um capítulo

1. Substitua o MP3 e atualize a duração e as partes em `dados.json`.
2. Refaça o arquivo do capítulo em `sincronia/`: `[segundo, começo do texto sem acento nem pontuação, [segundos das outras frases]]`.
3. Rode `python3 gerar.py ../efrem.io/_data/guia_audio.yml`.
4. Faça o commit aqui e no repositório do site.

O histórico guarda todas as versões dos arquivos, então vale regravar só quando o texto do capítulo mudar.

## Vozes

- Português: [Rápido](https://huggingface.co/edwixx/rapido-tts), licença Apache 2.0.
- Inglês: [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), licença Apache 2.0.
