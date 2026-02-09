from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.task import Task
from app.models.audit import TaskAudit
from app.schemas.task_schema import TaskSchema
from app.services.task_service import TaskService
from app.utils.permissions import role_required

bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")
schema = TaskSchema()
many_schema = TaskSchema(many=True)

@bp.get("")
@jwt_required()
def list_tasks():
    return many_schema.dump(Task.query.all())

@bp.post("")
@jwt_required()
def create_task():
    uid = get_jwt_identity()
    task = TaskService.create(request.json, uid)
    return schema.dump(task), 201

@bp.get("/<int:task_id>")
@jwt_required()
def get_task(task_id):
    return schema.dump(Task.query.get_or_404(task_id))

@bp.put("/<int:task_id>/status")
@role_required(["MANAGER","ADMIN"])
def update_status(task_id):
    task = Task.query.get_or_404(task_id)
    updated = TaskService.update_status(
        task,
        request.json["status"],
        str(get_jwt_identity())
    )
    return schema.dump(updated)

@bp.get("/<int:task_id>/audit")
@jwt_required()
def audit(task_id):
    rows = TaskAudit.query.filter_by(task_id=task_id).all()
    return [
        {"action": r.action, "actor": r.actor, "ts": r.timestamp.isoformat()}
        for r in rows
    ]
