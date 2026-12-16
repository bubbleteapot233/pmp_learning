# 纯对话模式的可选平台设置

默认使用 [HTML 工作台](../pilot/README.md)，无需执行此页配置。以下仅适用于明确选择[纯对话模式](chat-mode.md)的用户。加载根目录 Skill 后，请先说「使用纯对话模式」。若只上传部分文件，也需提供 `references/chat-mode.md`。文中路径均以仓库根目录为基准。

## 一、用户在哪里收到消息

默认方式：**AI 在对话中直接输出**。AI 的回复就是当天的知识点、案例和练习题，不需要飞书、Webhook 或 API Key。

| 接收方式 | 需要配置什么 | 什么时候用 |
|---------|-------------|-----------|
| 对话内输出（默认） | 什么都不用配置 | 所有 AI 助手，新手首选 |
| 本地文件 | 无，AI 需要文件写入权限 | 想留档、打印或离线复习 |
| 飞书私聊（lark-cli） | 安装并登录 lark-cli，设置环境变量 `FEISHU_USER_ID` | 每天定时在飞书收到内容 |
| 飞书群机器人（Webhook） | 创建群机器人，设置环境变量 `FEISHU_WEBHOOK_URL` | 团队共同备考 |
| 钉钉 / 企微机器人 | 对应平台 Webhook URL | 已在用对应 IM |

飞书推送是可选项。只有用户明确说"每天定时发到飞书/钉钉/企微"时，才需要看第五节。

## 二、两个目录：Skill 目录与学习目录

| 目录 | 放什么 | 要不要改 |
|------|--------|---------|
| Skill 目录 | `SKILL.md`、`references/`、`templates/` | 不写用户数据，升级时整体替换 |
| 学习目录 | `pmp_progress.json`、`PMP_Study_Plan.md`、`DayNN_*.md` | 每天由 AI 读写，属于用户数据 |

- 学习目录默认是当前工作区或对话目录，也可以由用户指定（如 `C:\Users\<用户名>\Documents\PMP\` 或 `~/PMP/`）。
- 首次使用时，AI 把进度文件和学习计划创建在学习目录，不写进 Skill 安装目录。
- 换电脑或换 AI 平台时，只需要复制学习目录里的 `pmp_progress.json` 和 `PMP_Study_Plan.md`。

## 三、Qoder 安装与使用

Qoder 原生支持 skill 目录加载。

### 1. 安装

把仓库里的 `pmp_learning` 文件夹复制到下面两个位置之一，**目标文件夹名改成 `pmp-learning`**（连字符，与 `SKILL.md` 里的 `name: pmp-learning` 保持一致）：

- **用户级**（所有项目可用）：`~/.qoder/skills/pmp-learning/`
  - Windows 对应 `C:\Users\<用户名>\.qoder\skills\pmp-learning\`
- **项目级**（只在某个项目可用）：`<项目根目录>/.qoder/skills/pmp-learning/`

Git Bash / macOS / Linux：

```bash
mkdir -p ~/.qoder/skills
cp -r pmp_learning ~/.qoder/skills/pmp-learning
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force "$HOME\.qoder\skills" | Out-Null
Copy-Item -Recurse -Force ".\pmp_learning" "$HOME\.qoder\skills\pmp-learning"
```

安装完成后的目录应包含 `SKILL.md`、`README.md`、`references/`、`templates/`、`scripts/`。

### 2. 开始使用

1. 用 Qoder 打开你的**学习目录**作为工作区；没有学习目录就新建一个空文件夹并打开。
2. 在对话里输入 `/pmp-learning` 调用技能，或直接说"我是 AI 新手，帮我开始 PMP 备考，考试日期是 <YYYY-MM-DD>"；考试日期还没定就说"考试日期还没定"。
3. AI 会在工作区自动创建 `pmp_progress.json` 和 `PMP_Study_Plan.md`，并在对话里输出 Day 1 内容。
4. 以后每天说"今日 PMP"；学完回复"学完了"或"做了 A 题错 N 题，薄弱点在 XX"，没学回复"今天没学"。

如果对话没有触发技能，重启会话或重新打开工作区后再试，也可以直接输入 `/pmp-learning`。

### 3. 消息与定时

- 默认在 Qoder 对话面板里收到学习内容，不需要任何额外配置。
- Qoder 如提供定时任务/自动化功能，可新建每日定时任务，指令填 `SKILL.md` 的"通用 Prompt"，工作目录设为学习目录；客户端没有该功能时，每天说一句"今日 PMP"即可。
- 需要发到飞书时，先按第五节配置 lark-cli 或 Webhook。

## 四、其他平台

### 1. 通用本地 Agent（WorkBuddy、Cursor、Claude Code、Cline 等）

1. 把整个 `pmp_learning` 文件夹复制到工作区（名称任意，例如 `pmp-learning/`）。
2. 打开**学习目录**（Skill 文件夹的上一级目录）。
3. 在对话里说：`请先阅读 pmp-learning/SKILL.md，然后带我备考 PMP，考试日期是 <YYYY-MM-DD>`（日期未定就不写这句）。
4. 如果平台支持常驻指令或项目规则，把 `SKILL.md` 设为常驻指令，之后直接说"今日 PMP"即可。
5. 学习内容在对话里收到；进度文件与学习计划生成在学习目录。

### 2. 对话式 AI（ChatGPT、Claude、Gemini、Kimi、豆包等）

1. 新建项目或对话，上传以下文件作为项目文件或附件：`SKILL.md`、`references/exam-config.json`、`references/pmp-knowledge-map.md`、`references/eco-2026.md`、`references/progress-schema.md`、`templates/study-plan-template.md`、`templates/progress-init-template.json`。
2. 说：`我是 AI 新手，帮我开始 PMP 备考，考试日期是 <YYYY-MM-DD>`（考试日期还没定就省略这一句）。
3. 平台不能直接写本地文件时，AI 会在对话中维护进度；每期结束前对 AI 说"把更新后的 pmp_progress.json 完整输出给我"，复制保存为本地文件 `pmp_progress.json`，下次对话上传或粘贴回来即可继续。
4. 这类平台没有定时推送，每次说"今日 PMP"触发。

只有一个消息输入框、不能上传文件时：把 `SKILL.md` 全文粘贴为第一条消息，再加上一句"请按这份指令带我备考 PMP"，也能开始。

### 3. 自动化平台（Coze、Dify、飞书 Aily、QoderWork 等）

1. 新建 Bot 或 Workflow，把 `SKILL.md` 内容写入系统提示词或知识库，`references/` 和 `templates/` 作为知识文件。
2. 配置定时触发器（例如每天 07:00），输入填 `SKILL.md` 中的通用 Prompt。
3. 输出节点选择平台消息卡片或 HTTP 请求节点（飞书 Webhook）。
4. 进度文件存放在平台支持的文件存储或数据库中；平台不支持持久化时，把 `pmp_progress.json` 内容放进 Bot 变量或数据库记录里。

## 五、IM 推送配置与调用代码（可选）

以下三种方式仅在用户明确要求定时发到 IM 且已完成配置时使用。三种方式共用同一个消息拆分函数：单条消息太长会被平台截断，长内容拆成 2-3 条发送，每条之间间隔 3 秒。

```python
def split_messages(text: str, max_chars: int) -> list[str]:
    parts, buf = [], ""
    for line in text.splitlines(keepends=True):
        if len(buf) + len(line) > max_chars and buf:
            parts.append(buf)
            buf = ""
        buf += line
    if buf:
        parts.append(buf)
    return parts or [text]
```

### 方式 A：lark-cli 私聊推送

1. 安装并登录 lark-cli（安装方式见 lark-cli 官方说明或对应平台文档）。
2. 获取接收人的 open_id，写入环境变量 `FEISHU_USER_ID`，不要写进 `SKILL.md` 或进度文件。
3. 设置环境变量：

```bash
# macOS / Linux / Git Bash（当前终端生效）
export FEISHU_USER_ID="ou_xxx"
# 长期生效：把上面一行加入 ~/.bashrc 或 ~/.zshrc
```

```powershell
# Windows PowerShell（当前窗口生效）
$env:FEISHU_USER_ID = "ou_xxx"
# 长期生效
setx FEISHU_USER_ID "ou_xxx"
```

4. 测试：

```bash
lark-cli im +messages-send --user-id "$FEISHU_USER_ID" --as bot --markdown "PMP 测试消息"
```

不同版本的命令参数可能略有差异，以 `lark-cli im +messages-send --help` 为准。AI 发送学习内容时用下面的调用代码：

```python
import os, subprocess, time
from datetime import date

def send_lark_cli(markdown_text: str, day_tag: str) -> None:
    user_id = os.environ["FEISHU_USER_ID"]
    for i, chunk in enumerate(split_messages(markdown_text, 4000), 1):
        cmd = [
            "lark-cli", "im", "+messages-send",
            "--user-id", user_id, "--as", "bot", "--markdown", chunk,
            "--idempotency-key", f"pmp-{day_tag}-{i}",
        ]
        subprocess.run(cmd, check=True)
        time.sleep(3)
```

`--idempotency-key` 用于同一天重复执行时防止重复发送；当前 lark-cli 版本不支持该参数时删掉这一行，并依赖发送前先检查进度文件避免重发。

### 方式 B：飞书群机器人 Webhook

1. 打开要接收消息的飞书群，进入 设置 → 群机器人 → 添加机器人 → 自定义机器人，复制 Webhook 地址。
2. 设置环境变量 `FEISHU_WEBHOOK_URL`（方法同方式 A）。
3. 运行下面的脚本发送测试卡片，AI 发送学习内容时复用同一个函数：

```python
import os, time, requests

def send_feishu_card(markdown_text: str) -> None:
    url = os.environ["FEISHU_WEBHOOK_URL"]
    for chunk in split_messages(markdown_text, 3500):
        payload = {
            "msg_type": "interactive",
            "card": {
                "header": {
                    "title": {"tag": "plain_text", "content": "今日 PMP 学习内容"},
                    "template": "blue",
                },
                "elements": [{"tag": "markdown", "content": chunk}],
            },
        }
        resp = requests.post(url, json=payload, timeout=15)
        resp.raise_for_status()
        time.sleep(3)
```

### 方式 C：钉钉 / 企微群机器人

1. 在群设置中添加自定义机器人，复制 Webhook 地址并保存为环境变量（如 `DINGTALK_WEBHOOK_URL`、`WECOM_WEBHOOK_URL`）。
2. 让 AI 按对应平台的 Markdown 消息格式 POST 到 Webhook。钉钉和企微的签名校验、消息字段与飞书不同，以各自开放平台文档为准。

## 六、换平台与自检

**换平台继续学**：把学习目录中的 `pmp_progress.json` 和 `PMP_Study_Plan.md` 复制到新环境，按对应章节装好 Skill，说"继续我的 PMP 备考"即可从上次进度接着学。

**自检清单**：

1. 说"今日 PMP"或"开始 PMP 备考"，AI 能在对话里给出当天内容。
2. 学习目录出现 `pmp_progress.json`（以及 `PMP_Study_Plan.md`）。
3. 每期内容结尾有 3 个反馈选项："学完了""今天没学""做了 A 题错 N 题，薄弱点在 XX"。
4. 只有配置了飞书推送时，才需要再测试一条飞书测试消息能否收到。
5. 检查 `pmp_progress.json`：推送后当日 `daily_log` 的 `status` 是 `pushed`，`completed_topics` 为空；只有你回复"学完了"之后才出现 `completed`。
