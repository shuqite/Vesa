## About Vesa
- Vesa is Discord bot, that uses local LLMs to chat and talk with you

![alt text](https://github.com/shuqite/Vesa/blob/main/src/Images/image1.png?raw=true)

## Installation guide
1. Copy .env.example to .env and fill it with your parameters
2. ```bash
   docker compose build
   docker compose up (-d optionally)
   ```

### Dependencies:
- Docker Compose
- Openai-based client
- Discord bot API


## Versions:
* 0.1 - just chatting w/out context (images working) and docker compose
* 0.2 (current) - clearier stuff
* 0.3 - context via postgresql+pgvector+rerankers
* 0.x — tts
* 1.0 - vtube model
* 1.x - adding some random funny stuff
