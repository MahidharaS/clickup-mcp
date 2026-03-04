from mcp.server.fastmcp import FastMCP
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("ClickUp MCP", host="0.0.0.0", port=8080)
API_KEY = os.getenv("CLICKUP_API_KEY")
BASE = "https://api.clickup.com/api/v2"


def headers():
    return {"Authorization": API_KEY, "Content-Type": "application/json"}


# ─────────────────────────────────────────────
# 👤 USER & WORKSPACE
# ─────────────────────────────────────────────


@mcp.tool()
async def get_current_user() -> str:
    """Get the currently authenticated user's info"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/user", headers=headers())
        return r.text


@mcp.tool()
async def get_workspaces() -> str:
    """Get all workspaces (teams) the user has access to"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/team", headers=headers())
        return r.text


@mcp.tool()
async def get_workspace_members(team_id: str) -> str:
    """Get all members of a workspace"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/team/{team_id}/member", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 📁 SPACES
# ─────────────────────────────────────────────


@mcp.tool()
async def get_spaces(team_id: str, archived: bool = False) -> str:
    """Get all spaces in a workspace"""
    async with httpx.AsyncClient() as c:
        r = await c.get(
            f"{BASE}/team/{team_id}/space",
            headers=headers(),
            params={"archived": archived},
        )
        return r.text


@mcp.tool()
async def get_space(space_id: str) -> str:
    """Get details of a specific space"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/space/{space_id}", headers=headers())
        return r.text


@mcp.tool()
async def create_space(team_id: str, name: str) -> str:
    """Create a new space in a workspace"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/team/{team_id}/space", headers=headers(), json={"name": name}
        )
        return r.text


@mcp.tool()
async def update_space(space_id: str, name: str) -> str:
    """Update a space's name"""
    async with httpx.AsyncClient() as c:
        r = await c.put(
            f"{BASE}/space/{space_id}", headers=headers(), json={"name": name}
        )
        return r.text


@mcp.tool()
async def delete_space(space_id: str) -> str:
    """Delete a space"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/space/{space_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 📂 FOLDERS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_folders(space_id: str, archived: bool = False) -> str:
    """Get all folders in a space"""
    async with httpx.AsyncClient() as c:
        r = await c.get(
            f"{BASE}/space/{space_id}/folder",
            headers=headers(),
            params={"archived": archived},
        )
        return r.text


@mcp.tool()
async def get_folder(folder_id: str) -> str:
    """Get details of a specific folder"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/folder/{folder_id}", headers=headers())
        return r.text


@mcp.tool()
async def create_folder(space_id: str, name: str) -> str:
    """Create a new folder in a space"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/space/{space_id}/folder", headers=headers(), json={"name": name}
        )
        return r.text


@mcp.tool()
async def update_folder(folder_id: str, name: str) -> str:
    """Rename a folder"""
    async with httpx.AsyncClient() as c:
        r = await c.put(
            f"{BASE}/folder/{folder_id}", headers=headers(), json={"name": name}
        )
        return r.text


@mcp.tool()
async def delete_folder(folder_id: str) -> str:
    """Delete a folder"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/folder/{folder_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 📋 LISTS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_lists(folder_id: str, archived: bool = False) -> str:
    """Get all lists in a folder"""
    async with httpx.AsyncClient() as c:
        r = await c.get(
            f"{BASE}/folder/{folder_id}/list",
            headers=headers(),
            params={"archived": archived},
        )
        return r.text


@mcp.tool()
async def get_folderless_lists(space_id: str, archived: bool = False) -> str:
    """Get lists that are directly in a space (no folder)"""
    async with httpx.AsyncClient() as c:
        r = await c.get(
            f"{BASE}/space/{space_id}/list",
            headers=headers(),
            params={"archived": archived},
        )
        return r.text


@mcp.tool()
async def get_list(list_id: str) -> str:
    """Get details of a specific list"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/list/{list_id}", headers=headers())
        return r.text


@mcp.tool()
async def create_list(folder_id: str, name: str, content: str = "") -> str:
    """Create a new list in a folder"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/folder/{folder_id}/list",
            headers=headers(),
            json={"name": name, "content": content},
        )
        return r.text


@mcp.tool()
async def update_list(list_id: str, name: str = None, content: str = None) -> str:
    """Update a list's name or description"""
    body = {}
    if name:
        body["name"] = name
    if content:
        body["content"] = content
    async with httpx.AsyncClient() as c:
        r = await c.put(f"{BASE}/list/{list_id}", headers=headers(), json=body)
        return r.text


@mcp.tool()
async def delete_list(list_id: str) -> str:
    """Delete a list"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/list/{list_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# ✅ TASKS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_tasks(list_id: str, archived: bool = False, page: int = 0) -> str:
    """Get tasks in a list (100 per page)"""
    async with httpx.AsyncClient() as c:
        r = await c.get(
            f"{BASE}/list/{list_id}/task",
            headers=headers(),
            params={"archived": archived, "page": page},
        )
        return r.text


@mcp.tool()
async def get_task(task_id: str) -> str:
    """Get full details of a specific task"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/task/{task_id}", headers=headers())
        return r.text


@mcp.tool()
async def create_task(
    list_id: str,
    name: str,
    description: str = "",
    priority: int = None,
    due_date: str = None,
    assignees: str = "",
) -> str:
    """
    Create a new task in a list.
    priority: 1=Urgent, 2=High, 3=Normal, 4=Low
    due_date: Unix timestamp in milliseconds e.g. '1700000000000'
    assignees: comma-separated user IDs e.g. '12345,67890'
    """
    body = {"name": name, "description": description}
    if priority:
        body["priority"] = priority
    if due_date:
        body["due_date"] = int(due_date)
    if assignees:
        body["assignees"] = [int(i.strip()) for i in assignees.split(",") if i.strip()]
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{BASE}/list/{list_id}/task", headers=headers(), json=body)
        return r.text


@mcp.tool()
async def update_task(
    task_id: str,
    name: str = None,
    description: str = None,
    status: str = None,
    priority: int = None,
    due_date: str = None,
) -> str:
    """
    Update a task's fields.
    priority: 1=Urgent, 2=High, 3=Normal, 4=Low
    due_date: Unix timestamp in milliseconds
    """
    body = {}
    if name:
        body["name"] = name
    if description:
        body["description"] = description
    if status:
        body["status"] = status
    if priority:
        body["priority"] = priority
    if due_date:
        body["due_date"] = int(due_date)
    async with httpx.AsyncClient() as c:
        r = await c.put(f"{BASE}/task/{task_id}", headers=headers(), json=body)
        return r.text


@mcp.tool()
async def delete_task(task_id: str) -> str:
    """Delete a task permanently"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/task/{task_id}", headers=headers())
        return r.text


@mcp.tool()
async def get_filtered_team_tasks(
    team_id: str, assignees: str = "", statuses: str = "", due_date_gt: str = ""
) -> str:
    """
    Get tasks across entire workspace with filters.
    assignees: comma-separated user IDs
    statuses: comma-separated statuses e.g. 'open,in progress'
    due_date_gt: Unix timestamp ms — return tasks due after this date
    """
    params = {}
    if assignees:
        params["assignees[]"] = assignees.split(",")
    if statuses:
        params["statuses[]"] = statuses.split(",")
    if due_date_gt:
        params["due_date_gt"] = due_date_gt
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/team/{team_id}/task", headers=headers(), params=params)
        return r.text


@mcp.tool()
async def move_task_to_list(task_id: str, list_id: str) -> str:
    """Move a task to a different list"""
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{BASE}/list/{list_id}/task/{task_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 💬 TASK COMMENTS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_task_comments(task_id: str) -> str:
    """Get all comments on a task"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/task/{task_id}/comment", headers=headers())
        return r.text


@mcp.tool()
async def create_task_comment(
    task_id: str, comment_text: str, notify_all: bool = False
) -> str:
    """Post a comment on a task"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/task/{task_id}/comment",
            headers=headers(),
            json={"comment_text": comment_text, "notify_all": notify_all},
        )
        return r.text


@mcp.tool()
async def update_comment(comment_id: str, comment_text: str) -> str:
    """Edit an existing comment"""
    async with httpx.AsyncClient() as c:
        r = await c.put(
            f"{BASE}/comment/{comment_id}",
            headers=headers(),
            json={"comment_text": comment_text},
        )
        return r.text


@mcp.tool()
async def delete_comment(comment_id: str) -> str:
    """Delete a comment"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/comment/{comment_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# ⏱️ TIME TRACKING
# ─────────────────────────────────────────────


@mcp.tool()
async def get_time_entries(
    team_id: str, start_date: str = "", end_date: str = ""
) -> str:
    """
    Get time tracked entries for a workspace.
    start_date / end_date: Unix timestamps in milliseconds
    """
    params = {}
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    async with httpx.AsyncClient() as c:
        r = await c.get(
            f"{BASE}/team/{team_id}/time_entries", headers=headers(), params=params
        )
        return r.text


@mcp.tool()
async def start_time_tracking(team_id: str, task_id: str, description: str = "") -> str:
    """Start a timer on a task"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/team/{team_id}/time_entries/start",
            headers=headers(),
            json={"tid": task_id, "description": description},
        )
        return r.text


@mcp.tool()
async def stop_time_tracking(team_id: str) -> str:
    """Stop the currently running timer"""
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{BASE}/team/{team_id}/time_entries/stop", headers=headers())
        return r.text


@mcp.tool()
async def create_time_entry(
    team_id: str, task_id: str, start: str, duration: str, description: str = ""
) -> str:
    """
    Manually log a time entry.
    start: Unix timestamp in milliseconds
    duration: Duration in milliseconds e.g. '3600000' for 1 hour
    """
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/team/{team_id}/time_entries",
            headers=headers(),
            json={
                "tid": task_id,
                "start": int(start),
                "duration": int(duration),
                "description": description,
            },
        )
        return r.text


# ─────────────────────────────────────────────
# 🎯 GOALS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_goals(team_id: str) -> str:
    """Get all goals in a workspace"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/team/{team_id}/goal", headers=headers())
        return r.text


@mcp.tool()
async def create_goal(
    team_id: str,
    name: str,
    due_date: str,
    description: str = "",
    color: str = "#32A852",
) -> str:
    """
    Create a new goal.
    due_date: Unix timestamp in milliseconds
    color: Hex color string
    """
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/team/{team_id}/goal",
            headers=headers(),
            json={
                "name": name,
                "due_date": int(due_date),
                "description": description,
                "color": color,
            },
        )
        return r.text


@mcp.tool()
async def update_goal(goal_id: str, name: str = None, description: str = None) -> str:
    """Update a goal"""
    body = {}
    if name:
        body["name"] = name
    if description:
        body["description"] = description
    async with httpx.AsyncClient() as c:
        r = await c.put(f"{BASE}/goal/{goal_id}", headers=headers(), json=body)
        return r.text


@mcp.tool()
async def delete_goal(goal_id: str) -> str:
    """Delete a goal"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/goal/{goal_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 🔔 WEBHOOKS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_webhooks(team_id: str) -> str:
    """Get all webhooks for a workspace"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/team/{team_id}/webhook", headers=headers())
        return r.text


@mcp.tool()
async def create_webhook(
    team_id: str, endpoint: str, events: str = "taskCreated,taskUpdated,taskDeleted"
) -> str:
    """
    Create a webhook.
    endpoint: Your public URL to receive events
    events: Comma-separated list of events e.g. 'taskCreated,taskUpdated'
    """
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/team/{team_id}/webhook",
            headers=headers(),
            json={"endpoint": endpoint, "events": events.split(",")},
        )
        return r.text


@mcp.tool()
async def delete_webhook(webhook_id: str) -> str:
    """Delete a webhook"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/webhook/{webhook_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 🏷️ TAGS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_space_tags(space_id: str) -> str:
    """Get all tags in a space"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/space/{space_id}/tag", headers=headers())
        return r.text


@mcp.tool()
async def create_space_tag(
    space_id: str, name: str, tag_fg: str = "#ffffff", tag_bg: str = "#000000"
) -> str:
    """Create a new tag in a space"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/space/{space_id}/tag",
            headers=headers(),
            json={"tag": {"name": name, "tag_fg": tag_fg, "tag_bg": tag_bg}},
        )
        return r.text


@mcp.tool()
async def add_tag_to_task(task_id: str, tag_name: str) -> str:
    """Add a tag to a task"""
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{BASE}/task/{task_id}/tag/{tag_name}", headers=headers())
        return r.text


@mcp.tool()
async def remove_tag_from_task(task_id: str, tag_name: str) -> str:
    """Remove a tag from a task"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/task/{task_id}/tag/{tag_name}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 📎 ATTACHMENTS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_task_attachments(task_id: str) -> str:
    """Get all attachments on a task"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/task/{task_id}", headers=headers())
        import json

        data = r.json()
        attachments = data.get("attachments", [])
        return json.dumps(attachments)


# ─────────────────────────────────────────────
# 👥 MEMBERS & GUESTS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_task_members(task_id: str) -> str:
    """Get all members assigned to a task"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/task/{task_id}/member", headers=headers())
        return r.text


@mcp.tool()
async def get_list_members(list_id: str) -> str:
    """Get all members who have access to a list"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/list/{list_id}/member", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 🔗 DEPENDENCIES
# ─────────────────────────────────────────────


@mcp.tool()
async def add_task_dependency(
    task_id: str, depends_on: str = "", dependency_of: str = ""
) -> str:
    """
    Add a dependency to a task.
    depends_on: task_id that must be completed first
    dependency_of: task_id that depends on this task
    """
    body = {}
    if depends_on:
        body["depends_on"] = depends_on
    if dependency_of:
        body["dependency_of"] = dependency_of
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/task/{task_id}/dependency", headers=headers(), json=body
        )
        return r.text


@mcp.tool()
async def delete_task_dependency(
    task_id: str, depends_on: str = "", dependency_of: str = ""
) -> str:
    """Remove a dependency from a task"""
    params = {}
    if depends_on:
        params["depends_on"] = depends_on
    if dependency_of:
        params["dependency_of"] = dependency_of
    async with httpx.AsyncClient() as c:
        r = await c.delete(
            f"{BASE}/task/{task_id}/dependency", headers=headers(), params=params
        )
        return r.text


# ─────────────────────────────────────────────
# 🔍 CUSTOM FIELDS
# ─────────────────────────────────────────────


@mcp.tool()
async def get_accessible_custom_fields(list_id: str) -> str:
    """Get all custom fields available in a list"""
    async with httpx.AsyncClient() as c:
        r = await c.get(f"{BASE}/list/{list_id}/field", headers=headers())
        return r.text


@mcp.tool()
async def set_custom_field_value(task_id: str, field_id: str, value: str) -> str:
    """Set the value of a custom field on a task"""
    async with httpx.AsyncClient() as c:
        r = await c.post(
            f"{BASE}/task/{task_id}/field/{field_id}",
            headers=headers(),
            json={"value": value},
        )
        return r.text


@mcp.tool()
async def remove_custom_field_value(task_id: str, field_id: str) -> str:
    """Clear the value of a custom field on a task"""
    async with httpx.AsyncClient() as c:
        r = await c.delete(f"{BASE}/task/{task_id}/field/{field_id}", headers=headers())
        return r.text


# ─────────────────────────────────────────────
# 🚀 RUN SERVER
# ─────────────────────────────────────────────

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
