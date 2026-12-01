# junwei-tools

SHENGHU SmartPlan 是一个面向多工序制造的智能排产演示项目，包含 CP-SAT 排产、甘特图、车间看板、异常推演和可解释分析。

## GitHub Pages

Pages 使用 GitHub Actions 调用根目录的 `build.py`，构建 `frontend/` 并发布根目录 `dist/`。静态演示使用内置 Mock 数据，因此 Pages 不需要启动 FastAPI 后端。

发布后入口为：

`https://<你的 GitHub 用户名>.github.io/junwei-tools/`

独立演示页为：

`https://<你的 GitHub 用户名>.github.io/junwei-tools/presentation.html`

## 本地运行

```powershell
cd frontend
npm ci
npm run dev
```

完整 Pages 构建：

```powershell
python build.py
```

## 后端联调

复制 `.env.example` 为 `.env`，填写自己的 `DEEPSEEK_API_KEY`，再按 `requirements.txt` 安装依赖并启动 FastAPI。密钥文件不要提交到仓库。
