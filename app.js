/* Task Manager frontend logic (Vue 3, no build step).
   Authored by: Wang Fang (kanban board / frontend owner)
   Module: M01 - kanban UI

   The page works in two modes:
   - "api":  the Flask backend is reachable -> all data is read/written via REST API.
   - "demo": no backend -> falls back to built-in sample data stored in localStorage,
             so the page can be opened directly from disk for demonstration.
*/

const { createApp } = Vue;

const API_BASE = ""; // same origin (either file:// with CORS backend, or served by Flask)

const STATUS_COLUMNS = [
  { key: "todo", label: "待办" },
  { key: "in_progress", label: "进行中" },
  { key: "done", label: "已完成" },
];

const PRIORITY_TEXT = { high: "高", medium: "中", low: "低" };
const STATUS_TEXT = { todo: "待办", in_progress: "进行中", done: "已完成" };

const DEMO_USERS = [
  { id: 1, username: "zhangwei", display_name: "Zhang Wei", email: "zhangwei@example.com" },
  { id: 2, username: "guantongxin", display_name: "关童心", email: "guantongxin@example.com" },
  { id: 3, username: "wangfang", display_name: "Wang Fang", email: "wangfang@example.com" },
  { id: 4, username: "zhaoming", display_name: "Zhao Ming", email: "zhaoming@example.com" },
];

function demoSeedTasks() {
  return [
    { id: 1, title: "设计数据库表结构", description: "创建 User、Task、Comment 的 SQLAlchemy 数据模型。", status: "done", priority: "high", due_date: "2026-10-16", assignee_id: 1, assignee: DEMO_USERS[0], comment_count: 2 },
    { id: 2, title: "开发任务 CRUD 接口", description: "实现任务创建 / 查询 / 更新 / 删除的 Flask 接口。", status: "done", priority: "high", due_date: "2026-10-20", assignee_id: 2, assignee: DEMO_USERS[1], comment_count: 1 },
    { id: 3, title: "开发看板界面", description: "Vue.js 三列看板，支持任务卡片拖拽。", status: "in_progress", priority: "high", due_date: "2026-10-23", assignee_id: 3, assignee: DEMO_USERS[2], comment_count: 1 },
    { id: 4, title: "编写接口集成测试", description: "用 pytest 覆盖任务流程与评论流程。", status: "in_progress", priority: "medium", due_date: "2026-10-22", assignee_id: 4, assignee: DEMO_USERS[3], comment_count: 0 },
    { id: 5, title: "编写项目文档", description: "README、架构设计、工作流与接口文档。", status: "todo", priority: "medium", due_date: "2026-10-23", assignee_id: 1, assignee: DEMO_USERS[0], comment_count: 0 },
    { id: 6, title: "演示彩排", description: "准备现场演示并修复剩余的界面问题。", status: "todo", priority: "low", due_date: "2026-10-24", assignee_id: 3, assignee: DEMO_USERS[2], comment_count: 0 },
  ];
}

const DEMO_COMMENTS = [
  { id: 1, task_id: 1, author: DEMO_USERS[1], body: "表结构没问题，评论表目前够用了。", created_at: "2026-10-14T09:12:00" },
  { id: 2, task_id: 1, author: DEMO_USERS[0], body: "谢谢，发布前我会加上索引。", created_at: "2026-10-14T09:30:00" },
  { id: 3, task_id: 2, author: DEMO_USERS[2], body: "接口文档已更新到 docs/api.md。", created_at: "2026-10-19T14:05:00" },
  { id: 4, task_id: 3, author: DEMO_USERS[3], body: "看板布局完成，今天开始做拖拽。", created_at: "2026-10-21T10:40:00" },
];

async function apiFetch(path, options) {
  const resp = await fetch(API_BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!resp.ok) {
    const body = await resp.json().catch(() => ({}));
    throw new Error(body.error || `HTTP ${resp.status}`);
  }
  return resp.json();
}

createApp({
  data() {
    return {
      mode: "demo",
      tasks: [],
      users: DEMO_USERS,
      search: "",
      priorityFilter: "",
      columns: STATUS_COLUMNS,
      statusOptions: STATUS_COLUMNS,
      draggingId: null,
      dragOver: null,
      showModal: false,
      editing: null,
      form: { title: "", description: "", priority: "medium", due_date: "", assignee_id: null },
      detailTask: null,
      detailComments: [],
      commentBody: "",
      commentAuthorId: null,
    };
  },

  async mounted() {
    await this.detectMode();
    if (this.mode === "api") {
      await this.loadFromApi();
    } else {
      this.loadFromDemo();
    }
  },

  methods: {
    async detectMode() {
      try {
        const h = await fetch(API_BASE + "/api/health", { method: "GET" });
        if (h.ok) this.mode = "api";
      } catch (_) {
        this.mode = "demo";
      }
    },

    async loadFromApi() {
      const [tasksRes, usersRes] = await Promise.all([
        apiFetch("/api/tasks"),
        apiFetch("/api/users"),
      ]);
      this.tasks = tasksRes.tasks;
      this.users = usersRes.users;
    },

    loadFromDemo() {
      const saved = localStorage.getItem("taskmanager_demo_tasks");
      this.tasks = saved ? JSON.parse(saved) : demoSeedTasks();
      localStorage.setItem("taskmanager_demo_tasks", JSON.stringify(this.tasks));
    },

    filteredTasks(statusKey) {
      const q = (this.search || "").toLowerCase().trim();
      return this.tasks.filter((t) => {
        if (t.status !== statusKey) return false;
        if (this.priorityFilter && t.priority !== this.priorityFilter) return false;
        if (q && !(t.title + " " + (t.description || "")).toLowerCase().includes(q)) return false;
        return true;
      });
    },

    initials(user) {
      if (!user) return "?";
      const parts = user.display_name.split(" ");
      return (parts[0][0] + (parts[1] ? parts[1][0] : "")).toUpperCase();
    },

    priorityText(priority) {
      return PRIORITY_TEXT[priority] || priority;
    },

    statusText(status) {
      return STATUS_TEXT[status] || status;
    },

    isOverdue(task) {
      if (!task.due_date || task.status === "done") return false;
      return task.due_date < new Date().toISOString().slice(0, 10);
    },

    openNewModal() {
      this.editing = null;
      this.form = { title: "", description: "", priority: "medium", due_date: "", assignee_id: null };
      this.showModal = true;
    },

    async saveTask() {
      if (!this.form.title.trim()) { alert("标题不能为空"); return; }
      const payload = {
        title: this.form.title,
        description: this.form.description,
        priority: this.form.priority,
        due_date: this.form.due_date || null,
        assignee_id: this.form.assignee_id,
      };
      try {
        if (this.mode === "api") {
          if (this.editing) {
            await apiFetch("/api/tasks/" + this.editing.id, { method: "PUT", body: JSON.stringify(payload) });
          } else {
            await apiFetch("/api/tasks", { method: "POST", body: JSON.stringify(payload) });
          }
          await this.loadFromApi();
        } else {
          if (this.editing) {
            Object.assign(this.editing, payload);
          } else {
            const user = this.users.find((u) => u.id === payload.assignee_id) || null;
            const task = {
              id: Date.now(),
              status: "todo",
              comment_count: 0,
              assignee: user,
              ...payload,
            };
            this.tasks.unshift(task);
          }
          this.persistDemo();
        }
        this.showModal = false;
      } catch (e) {
        alert("Error: " + e.message);
      }
    },

    openDetail(task) {
      this.detailTask = task;
      this.commentBody = "";
      this.commentAuthorId = this.users.length ? this.users[0].id : null;
      this.loadComments(task.id);
    },

    async loadComments(taskId) {
      if (this.mode === "api") {
        try {
          const res = await apiFetch(`/api/tasks/${taskId}/comments`);
          this.detailComments = res.comments;
        } catch (e) {
          this.detailComments = [];
        }
      } else {
        this.detailComments = DEMO_COMMENTS.filter((c) => c.task_id === taskId).map((c) => ({ ...c }));
      }
    },

    async addComment() {
      const body = this.commentBody.trim();
      if (!body) return;
      const authorId = this.commentAuthorId;
      if (!authorId) { alert("请先选择评论人"); return; }
      try {
        if (this.mode === "api") {
          await apiFetch(`/api/tasks/${this.detailTask.id}/comments`, {
            method: "POST",
            body: JSON.stringify({ body, author_id: authorId }),
          });
          await this.loadComments(this.detailTask.id);
        } else {
          const author = this.users.find((u) => u.id === authorId);
          this.detailComments.push({
            id: Date.now(),
            task_id: this.detailTask.id,
            author,
            body,
            created_at: new Date().toISOString(),
          });
        }
        this.commentBody = "";
      } catch (e) {
        alert("Error: " + e.message);
      }
    },

    onDragStart(task) {
      this.draggingId = task.id;
    },

    async onDrop(targetStatus) {
      const task = this.tasks.find((t) => t.id === this.draggingId);
      this.dragOver = null;
      if (!task || task.status === targetStatus) return;
      try {
        if (this.mode === "api") {
          await apiFetch(`/api/tasks/${task.id}/move`, {
            method: "POST",
            body: JSON.stringify({ status: targetStatus }),
          });
          await this.loadFromApi();
        } else {
          task.status = targetStatus;
          this.persistDemo();
        }
      } catch (e) {
        alert("Error: " + e.message);
      }
    },

    async moveTask(task, targetStatus) {
      this.draggingId = task.id;
      await this.onDrop(targetStatus);
    },

    async deleteTask(task) {
      if (!confirm(`确定删除任务"${task.title}"吗？`)) return;
      try {
        if (this.mode === "api") {
          await apiFetch("/api/tasks/" + task.id, { method: "DELETE" });
          await this.loadFromApi();
        } else {
          this.tasks = this.tasks.filter((t) => t.id !== task.id);
          this.persistDemo();
        }
        this.detailTask = null;
      } catch (e) {
        alert("Error: " + e.message);
      }
    },

    closeModal() { this.showModal = false; },
    closeDetail() { this.detailTask = null; },

    persistDemo() {
      localStorage.setItem("taskmanager_demo_tasks", JSON.stringify(this.tasks));
    },
  },
}).mount("#app");
