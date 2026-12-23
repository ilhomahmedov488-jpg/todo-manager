async def add_task(pool,title,description=None,priority=2):
    return await pool.execute(
        """
        insert into tasks (title,description,priority)
        values($1,$2,$3)

        """,
        title,description,priority
    )
async def get_all_tasks(pool):
    tasks=await pool.fetch('select *from tasks;')
    return tasks

async def get_not_done_task(pool):
    tasks =await pool.fetch('select *from tasks where is_done=false')
    return tasks
async def show_task(pool,id):
    task=await pool.fetchrow('select * from tasks where id=$1',id)
    return task
async def change_title(pool,new_title,id):
    return await pool.execute('update tasks set title=$2 where id=$1',id,new_title)
async def mark_done(pool,id):
    return await pool.execute('update tasks set is_done=true where id=$1',id)
async def delete(pool,id):
    return await pool.execute('delete from tasks where id=$1',id)
