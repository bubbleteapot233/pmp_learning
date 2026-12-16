# PMP Learning · AI 备考教练

用自己的 AI 制定学习计划，在浏览器中学习、答题和保存进度。每课三道情境题，交卷后把复盘发给 AI，结合答题表现调整下一课。

**[下载项目 ZIP](https://github.com/bubbleteapot233/pmp_learning/archive/refs/heads/main.zip)** · [工作台使用和迁移说明](pilot/README.md) · [知识范围与题库说明](pilot/AUDIT.md)

## 第一次使用

1. 解压后用电脑浏览器打开 `pilot/PMP.html`。建议使用桌面 Chrome 或 Edge。点击「新建独立档案」并选一个私人文件夹。看到「已保存到 My_PMP.json」再关闭页面。不支持文件写入时可以手动备份。
2. 填写时间、基础和考试日期（可留空）。点「复制计划与首课指令」，发给自己的 AI，把完整 JSON 回复粘回网页并点击「开始练习」。
3. 交卷后点「复制复盘与计划调整指令」，发给 AI，再把新课粘回网页。指令会带上学习历史摘要，不用自己重述。
4. 下次打开时核对档案连接状态。需要授权时点「重新连接」。改名、升级或换浏览器后，点「打开已有档案」选回原 JSON。

想先体验答题，可以直接展开「原创专项练习」。四组共 12 道原创模拟题，涉及 10 项考试任务。26 项任务索引用来记录已练范围，不能预测通过率。

## 选择入口

| 使用场景 | 怎么开始 |
|---|---|
| 普通 AI 对话用户 | 网页已内置生成指令，无需安装 Skill |
| Qoder 等本地 Agent | 将仓库内容放在技能目录 `pmp-learning/` 下，确保根目录 `SKILL.md` 在第一层。Qoder 示例为 `~/.qoder/skills/pmp-learning/SKILL.md`。更新已有安装时同步根文件和子目录，调用 `/pmp-learning` |
| 延续旧版学习记录或定时任务 | 明确说「使用纯对话模式」，参阅[兼容工作流](references/chat-mode.md)和[可选平台设置](references/platform-setup.md) |

需要能理解中文学习记录、生成指定 JSON、讲解选项并调整计划的 AI。可尝试自己的 ChatGPT、MiniMax、DeepSeek 或其他 AI。没有经过验证的最低模型版本。无需自行购买 API 或部署服务器。

## 数据与维护

- 网页档案与纯对话模式的 `pmp_progress.json` 不自动同步。请勿提交个人档案、付费教材或私人题库。
- [主 Skill](SKILL.md) 管理默认流程。[网页生成规则](pilot/SKILL.md) 与网页内置提示词保持一致，无需重复安装。
- 考试参数见 [exam-config.json](references/exam-config.json)。另可查看[知识地图](references/pmp-knowledge-map.md)、[考试任务](references/eco-2026.md)和[学习路线](templates/study-plan-template.md)。
- 在仓库根目录执行 `python scripts/check_exam_config.py` 和 `node scripts/check_pilot.cjs`。后者检查三处生成协议的一致性，并模拟浏览器和文件接口。真实设备仍需验证授权和保存。

## 许可

MIT License
