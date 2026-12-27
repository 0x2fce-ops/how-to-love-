# How to Love · 我爱你

**如果朋友遇到了和你相似的事，你会对他说什么？**

[在线试玩](https://how-to-love.pages.dev/) · [用示例信直接选角色](https://how-to-love.pages.dev/?demo=friends) · [本地运行](#本地运行)

π客松参赛作品。无需注册，用手机或电脑浏览器即可体验。

![实机画面，从左到右为拆信、选择角色、和年糕聊天](docs/game.jpg)

## 一封信的往返

写下最近的一件烦心事。寄出后，你会遇见七个有自己烦恼的角色。比如你写下「搬家后一直很孤单」，小猫年糕会告诉你，它也想和院子里的小猫玩，可是隔着玻璃，怎么叫它们都听不见。

你可以打字聊天，也可以点选倾听、拥抱等动作。爱心值达到 100 后，点击「查看回礼」。拆开飞回来的信，翻到明信片背面，看看对方记住了你说的哪句话。明信片可以保存，礼物可以收藏。

人们往往更容易体谅朋友，却对自己格外苛刻。游戏让玩家先做一次倾听者，再从一封回信里，听见自己也需要的安慰。

## 玩法如何实现

- **角色与开场**：浏览器用关键词匹配 10 类情绪，从 7 个角色、70 个手写场景中选取开场。卡片展示第一句，进入聊天后接着讲完整的故事。
- **聊天**：服务端把角色设定、角色开场、爱心值和最近最多 20 条消息发送给 DeepSeek。模型返回台词、情绪和分值变化，程序再限制分值。玩家倾诉自己的难处时，判定为倾诉的回合不加减分。
- **回信与礼物**：回信结合原信、聊天记录和一次具体的安慰。礼物从 15 个外部互动体验中选择。接口不可用时，页面会尝试使用本地预设内容。
- **画面**：原生 HTML、CSS 和 JavaScript，角色使用 SVG 绘制，明信片由 Canvas 生成。无需前端构建步骤。

## 本地运行

在仓库根目录操作。需要 Python 3、curl 和现代浏览器。

```sh
git clone https://github.com/0x2fce-ops/how-to-love-game.git
cd how-to-love-game
python3 preview.py
```

打开 [http://127.0.0.1:8876/](http://127.0.0.1:8876/)，保持终端运行，按 Ctrl+C 停止。请使用这个完整地址，服务会检查请求来源。直接双击 HTML 无法调用同源 API。

**默认模式**使用本地页面，AI 请求转发到在线 Demo 的 `/api`，依赖网络和在线服务。无需自行配置密钥。

**调试本地后端**时，另需 Node.js 24 和自己的 DeepSeek API 密钥。启动前通过环境变量设置 `DEEPSEEK_API_KEY`。以下命令适用于 Bash，输入时不回显密钥。

```bash
read -rsp "DeepSeek API Key: " DEEPSEEK_API_KEY
echo
export DEEPSEEK_API_KEY
python3 preview.py
unset DEEPSEEK_API_KEY
```

此时 `local.mjs` 调用本地 Worker 并直接请求 DeepSeek，费用由对应 API 账号承担。只修改提示词时请使用此模式验证。

## 独立部署到 Cloudflare Pages

1. 创建 Pages 项目，将 `public/` 作为站点根目录。直接上传时只打包该目录内的三个文件，确保 `_worker.js` 位于 ZIP 根层。
2. 在项目的生产环境变量与密钥设置中添加加密变量 `DEEPSEEK_API_KEY`，重新部署。预览环境如需使用 AI，请单独配置。
3. 打开部署地址，发送一条聊天消息。浏览器网络面板中 `POST /api` 的聊天响应应包含 `dialogueVersion: 3` 和 `reply`。完成一轮互动后，回信响应应包含 `reflection`。只看到页面显示文字不足以确认 AI 接口已接通。

## 文件导航

| 路径 | 用途 |
| --- | --- |
| [public/index.html](public/index.html) | 写信、选角、聊天、来信动画、明信片与收藏 |
| [public/_worker.js](public/_worker.js) | 请求校验、AI 提示词、分值处理与回信生成 |
| [public/gift.html](public/gift.html) | 兼容旧版收藏中的互动礼物 |
| [preview.py](preview.py) | 仅监听本机的预览服务 |
| [local.mjs](local.mjs) | 在 Node.js 中调用本地 Worker |

## 隐私与使用说明

建议用虚构故事试玩。信件和聊天内容会按功能发送到服务端及 DeepSeek，请勿填写真实姓名、联系方式或其他敏感信息。礼物收藏保存在当前浏览器中，外部礼物链接由第三方运营。请勿把 API 密钥写入网页或提交到 Git。作品用于互动叙事和情感陪伴，不提供医疗诊断。
