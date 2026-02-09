from app.extensions import db
from app.models.task import Task
from app.models.audit import TaskAudit

class TaskService:

    @staticmethod
    def create(data, user_id):
        task = Task(
            title=data["title"],
            description=data.get("description"),
            created_by=user_id
        )
        db.session.add(task)
        db.session.commit()

        TaskService._audit(task.id, "CREATE", str(user_id))
        return task

    @staticmethod
    def update_status(task, status, actor):
        task.status = status
        db.session.commit()
        TaskService._audit(task.id, f"STATUS->{status}", actor)
        return task

    @staticmethod
    def _audit(task_id, action, actor):
        db.session.add(TaskAudit(task_id=task_id, action=action, actor=actor))
        db.session.commit()
