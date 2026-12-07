from datetime import datetime, timezone
from tinydb import Query, TinyDB

DB_PATH = "quotes.json"

_db = TinyDB(DB_PATH)
_quotes_table = _db.table('quotes')

def add_quote(
    guild_id: int | None,
    channel_id: int | None,
    quoted_user_id: int,
    quoted_user_name: str,
    author_user_id: int,
    quote_text: str,
) -> int:
    doc_id = _quotes_table.insert({
        "guild_id": guild_id,
        "channel_id": channel_id,
        "quoted_user_id": quoted_user_id,
        "quoted_user_name": quoted_user_name,
        "author_user_id": author_user_id,
        "quote_text": quote_text,
        "created_at": datetime.now(timezone.utc).isoformat(),
    })
    return doc_id