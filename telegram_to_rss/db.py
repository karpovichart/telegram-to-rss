from tortoise import Tortoise
from telegram_to_rss.models import Feed


async def init_feeds_db(db_path: str):
    await Tortoise.init(
        db_url="sqlite://{}".format(db_path),
        modules={"models": ["telegram_to_rss.models"]},
    )
    # Generate the schema
    await Tortoise.generate_schemas(safe=True)

    # Add the username column to databases created by older versions.
    connection = Tortoise.get_connection("default")
    table_name = Feed._meta.db_table
    columns = await connection.execute_query_dict(
        f'PRAGMA table_info("{table_name}")'
    )
    if not any(column["name"] == "username" for column in columns):
        await connection.execute_script(
            f'ALTER TABLE "{table_name}" ADD COLUMN "username" VARCHAR(255)'
        )


async def close_feeds_db():
    await Tortoise.close_connections()
