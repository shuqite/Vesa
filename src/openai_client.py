import logging

from openai import AsyncClient

from src.config import settings
from src.role.role import pick_role
from src.translator import translate_response

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("LLM")

class OpenaiClient:
    def __init__(self) -> None:
        self.vesa_model = settings.openai.model
        self.vesa_role = pick_role(role=settings.openai.llm_prompt)
        self.client = AsyncClient(
            base_url=settings.openai.url,
            api_key=settings.openai.api_key
        )
        logger.info("API URL: %r", settings.openai.url)
        logger.info("MODEL: %r", settings.openai.model)
        logger.info("API KEY SET: %s", settings.openai.api_key)

    async def generate_response(
        self,
        msg:dict,
        think:bool,
        translate:bool
    ) -> str:
        logger.info(f"role: {settings.openai.llm_prompt} model: {self.vesa_model}")
        logger.info(f"think selected: {think}")
        messages = [
            {"role":"system","content":self.vesa_role},
            msg
        ]

        try:
            response = await self.client.chat.completions.create(
                model=self.vesa_model,
                messages=messages,
                extra_body= {"chat_template_kwargs": {"enable_thinking": think}}
            )
            result = str(response.choices[0].message.content)
            if translate:
                result = await translate_response(str(response.choices[0].message.content))
            logger.info(f"OPENAI Server result: {result}")
            return result
        except Exception as e:
            logger.error("OpenAI CLIENT ERROR: %s (%s)",
                e,
                type(e).__name__)
            return "Something broken in OpenAI CLIENT. Check logs"
