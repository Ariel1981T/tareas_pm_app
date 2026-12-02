

alter table tareas
    add column if not exists google_task_id text,
    add column if not exists google_tasklist_id text,
    add column if not exists google_sync_error text;


