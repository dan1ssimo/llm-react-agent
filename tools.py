from datetime import datetime, date
from pathlib import Path
from pydantic import BaseModel, Field
from langchain.tools import tool
from ddgs import DDGS

# ──────────────────────────────────────────────────────────────
# @tool декоратор автоматически преобразует функцию и её описание в JSON-схему, которую LLM сможет «понять» и использовать.
# ──────────────────────────────────────────────────────────────

DATA_DIR = Path("agent_data"); DATA_DIR.mkdir(exist_ok=True)

class AppendArgs(BaseModel):
    filepath: str = Field(..., description="Имя текстового файла в ./agent_data")
    content:  str = Field(..., description="Текст для записи в файл")

@tool(
    args_schema=AppendArgs,
    description="Добавить строку в локальный текстовый файл (agent_data/...) "
)
def append_to_file(filepath: str, content: str) -> str:
    path  = DATA_DIR / Path(filepath).name                 # без ../
    stamp = datetime.now().strftime("[%d.%m.%Y %H:%M] ")   # DD.MM.YYYY
    with path.open("a", encoding="utf-8") as f:
        f.write(stamp + content.rstrip() + "\n")
    return f"✅ Записано в {path.name}"

@tool("search_web", description="Ищет в DuckDuckGo (RU, неделя, 5 ссылок)")
def search_web(query: str, max_results: int = 5) -> str:
    with DDGS() as ddgs:
        hits = ddgs.text(query, region="ru-ru", time="w", max_results=max_results)
        return "\n".join(f"{hit['title']}: {hit['body']} -- {hit['href']}" for hit in hits[:max_results])