# 动漫个人站生成器 · Anime Portfolio Generator

填个人信息、上传图片，**一键生成风格统一的动漫个人站**——单个 HTML 文件，图片全部内嵌，打开就能看，部署到 GitHub Pages 或任意静态托管即可上线。

在线示例见 [`examples/xiaoming-demo.html`](examples/xiaoming-demo.html)：虚拟人「小明」的主页，整页配图均为统一的日系动漫重绘。

## 特性

- **一键生成**：网页版填表 + 传图，点一下下载成品；也提供命令行版批量生成
- **风格统一**：深色编辑风版式（Hero / About / 兴趣 / 教育 / 工作 / 奖项 / AI × 实践 / Connect），含滚动动效、ASCII 字符场、问答气泡和图片灯箱
- **动漫化处理**：内置动漫化滤镜（色块化 + 提饱和）统一照片色调；想要最佳效果，可先用任意 AI 绘图工具把照片重绘成动漫风格再上传
- **隐私优先**：所有处理都在本地完成，个人信息和图片不会上传到任何服务器
- **零依赖成品**：生成的是单个 HTML 文件，不需要构建、不需要后端

## 快速开始（网页版，推荐）

1. 下载本仓库，打开 `generator.html`
2. 填写个人信息（姓名、定位、学校、经历、联系方式等）
3. 按位置上传图片（20 个位置，可只传一部分，缺失的自动用占位插图）
4. 点「一键生成并下载 index.html」
5. 把 `index.html` 部署到 GitHub Pages / Vercel / 任意静态托管，或直接发给别人打开

## 快速开始（命令行版）

```bash
cp profile.example.json profile.json   # 改成你的信息
mkdir images                            # 放入图片，按文件名排序对应 20 个位置
python3 generate.py profile.json images/ -o dist/index.html

# 可选：对图片应用动漫化滤镜（需要 Pillow）
pip install pillow
python3 generate.py profile.json images/ --cartoonize
```

## 图片位置对照

| 编号 | 位置 | 编号 | 位置 |
| --- | --- | --- | --- |
| 00 | 主形象（竖版） | 10 | 电脑工作 |
| 01 | 旅行 | 11 | 活动现场 |
| 02 | 篮球 | 12 | 集体合影 |
| 03 | 徒步 | 13 | 留言墙 |
| 04 | 摄影 | 14 | 生活日常 |
| 05 | 校徽 A | 15 | 工作装 |
| 06 | 校徽 B | 16 | 参会证 |
| 07 | 校园合影 | 17 | 门店 |
| 08 | 活动拍摄 | 18 | 证书 |
| 09 | 团队协作 | 19 | 影像创作 |

兴趣、教育、工作等板块的文案结构与示例一致；想改板块文案，直接编辑 `template.html` 中对应文字即可（`{{...}}` 为自动填充的占位符）。

## 隐私提醒

- 生成过程全程本地运行，不联网、不上传
- 上传前请检查图片里的文字：校徽、证书、参会证、门店招牌、留言纸条、零食包装等都可能带个人信息，不想公开的先改掉、遮掉，或用 AI 重绘时把文字换成虚拟信息
- 示例中的「小明」为虚构角色，示例图为动漫重绘，不含任何真实个人信息

## 项目结构

```
├── generator.html            # 网页版生成器（填表 + 传图 + 一键下载）
├── generate.py               # 命令行版生成器
├── template.html             # 个人站模板（占位符版）
├── profile.example.json      # 个人信息示例
├── examples/
│   └── xiaoming-demo.html    # 虚拟人小明示例站
└── LICENSE                   # MIT
```

## 部署到 GitHub Pages

1. 把生成的 `index.html` 放进你的仓库根目录
2. 仓库 Settings → Pages → Source 选择对应分支
3. 几分钟后即可通过 `https://<用户名>.github.io/<仓库名>/` 访问

## License

[MIT](LICENSE)
