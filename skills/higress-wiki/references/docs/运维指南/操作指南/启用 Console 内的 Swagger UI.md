# 启用 Console 内的 Swagger UI

> Higress 官方文档 · Apache-2.0。离线版已转换格式、调整链接并对示例凭据做占位处理。

## K8s 部署

在 helm 安装或升级命令中添加 `--set higress-console.swagger.enabled=true` 参数即可。

## Docker Compose 部署

进入安装目录，在 `compose/env/console.env` 文件内添加以下两行内容，并重启 Higress 即可：

```bash
SPRINGDOC_API_DOCS_ENABLED=true
SPRINGDOC_SWAGGER_UI_ENABLED=true
```

## all-in-one 镜像部署

在 `docker run` 命令中添加 `-e SPRINGDOC_API_DOCS_ENABLED=true -e SPRINGDOC_SWAGGER_UI_ENABLED=true` 参数即可。

## 访问地址

`http://<higress-console-endpoint>/swagger-ui/index.html`

## 查看线上版本

https://higress.ai/swagger
