import asyncio
from db import get_connection ,create_tables
from task_repo import add_task,get_all_tasks,get_not_done_task,show_task,change_title,mark_done,delete
async def main():
    async with get_connection() as  pool:
        await create_tables(pool)
        while True:
            print('''
===== TODO =====
1. Show all tasks
2. Show not done tasks
3. Add a task
4. Show one task
5. Change a title
6. Mark as done
7. Delete a task
0. Exit
            ''')
            choose=input('Choose:')
            if choose=='1':
                data=await get_all_tasks(pool)
                if not data :
                    print('No tasks')
                for task in data:
                    status=f'{'❌' if not task['is_done'] else '✅' }'
                    priority=''
                    if task['priority']==1:
                        priority='high'
                    elif task['priority']==2:
                        priority='medium'
                    else :
                        priority='low'
                    print(status+' '+task['title']+' '+f'({priority})')
            elif choose=='2':
                data=await get_not_done_task(pool)
                if not data :
                    print('No tasks')
                for task in data:
                    priority=''
                    if task['priority']==1:
                        priority='high'
                    elif task['priority']==2:
                        priority='medium'
                    else :
                        priority='low'
                    print(task['title']+' '+f'({priority})')                                
            elif choose=='3':
                title=input('Enter task title: ')
                desc=input('enter task desc: ')
                priority=int(input('enter task priority from 1 to 3: '))
                response=await add_task (pool,title,desc,priority)
                print('task added' if response=='INSERT 0 1' else 'Eror')
            elif choose=='0':
                break
            elif choose=='4':
                try:
                    id=int(input('enter id:'))
                except ValueError:
                    print('enter a number!')
                    continue
                
                task = await show_task(pool, id)

                if task is None:
                    print('Task not found')
                    continue
                priority=''
                status=f'{'❌' if not task['is_done'] else '✅' }'
                if task['priority']==1:
                    priority='high'
                elif task['priority']==2:
                    priority='medium'
                else :
                    priority='low'
                print(status+' '+task['title']+' '+f'({priority})')
            elif choose=='5':
                try:
                    id=int(input('enter id:'))
                except ValueError:
                    print('enter a number!')
                    continue   
                title=input('enter new title: ') 
                a=await change_title(pool,title,id)
                if a=='UPDATE 1':
                    print('updated succes')
            elif choose=='6':
                try:
                    id=int(input('enter id:'))
                except ValueError:
                    print('enter a number!')
                    continue 
                a=await mark_done(pool,id)
                if a=='UPDATE 1':
                    print('updated succes')             
            elif choose=='7':
                try:
                    id=int(input('enter id:'))
                except ValueError:
                    print('enter a number!')
                    continue 
                a=await delete(pool,id)
                if a=='DELETE 1':
                    print('deleted succes')
                
asyncio.run(main())