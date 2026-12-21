# 六栏导航与离线检索

公开版附带 [3,738 条路径与官方地址](pages.tsv)。正文、图片权利归原权利人所有，未随仓库分发。数量指建表时的导航范围，动态数据以官网为准。

| 栏目 | 页面数 | 用途 |
|---|---:|---|
| [开发](https://developers.weixin.qq.com/miniprogram/dev/framework/quickstart/#小程序技术发展史) | 3,496 | 框架、组件、API、服务端、开发者工具、云开发等 16 栏 |
| [介绍](https://developers.weixin.qq.com/miniprogram/introduction/) | 10 | 注册、客服、扫码、插件、搜索 |
| [设计](https://developers.weixin.qq.com/miniprogram/design/) | 5 | 界面、大屏、适老化、无障碍、物料 |
| [运营](https://developers.weixin.qq.com/miniprogram/product/) | 163 | 运营规范、拒绝情形、资质、备案 |
| [数据](https://developers.weixin.qq.com/miniprogram/analysis/wedata/intro/) | 44 | 数据分析、经营工具、计费、体验分析 |
| [安全](https://developers.weixin.qq.com/miniprogram/security/basic/) | 20 | 安全指引、解决方案、微信网关 |

## 本地缓存

在 Skill 根目录运行。Python 3.10+，无需第三方包。第一条命令只预览范围，第二条从微信官方 Markdown 入口下载该栏。省略 `--prefix` 会选择全部页面，耗时较长。

```bash
python3 -B scripts/catalog.py --prefix 设计
python3 -B scripts/catalog.py --prefix 设计 --download
python3 -B scripts/search_docs.py 友好礼貌 --prefix 设计
python3 -B scripts/catalog.py --page '设计/微信小程序设计指南.md'
```

仅下载一页可在最后一条命令加 `--download`。缓存保存在 `~/.cache/wechat-miniprogram-wiki/pages.sqlite3`，只保存正文，图片与动态内容仍需在线查看。不要将缓存加入版本库。检索优先使用缓存，再查已有白泽正文，最后按目录定位原页。

重复下载跳过已缓存页。确认覆盖范围后加 `--download --refresh` 重新抓取，成功才替换对应页面。权限错误、限流或连续三次失败会中止，保留已完成页。检查错误及官网可用性后再续传，失败或未完成时说明实际覆盖数。

刷新缓存只更新表中已有页面。需要新增导航或完整图文快照时，使用白泽按上表六个入口重新盘点各子栏目及侧栏，按规范 URL 去重。仅在私有临时目录构建、预演差异并验证，保留既有路径。公开目录每行由本地相对路径与官方站内路径组成，以制表符分隔，不含正文、凭据或签名参数。
