import asyncpg
from config import database_url
def get_connection():
    return asyncpg.create_pool(
        database_url,max_size=10,
        min_size=2
    )
async def create_tables(pool):
    await pool.execute('''
    create table if not exists tasks(
        id serial primary key ,
        title varchar(255) not null,
        description text,
        priority integer default 2 check(priority in (1,2,3)),
        is_done boolean default false,
        created_at timestamp default current_timestamp);
        ''')