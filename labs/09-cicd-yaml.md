# ЛБ 9. Настройка конвейеров CI/CD как кода с помощью YAML

Исходная работа использует Azure resources, Azure App Service/SQL и Azure DevOps YAML pipeline.

## Исходные шаги ТЗ
- создать project;
- создать Azure resource group/Web App/SQL;
- настроить App Service plan и SQL Server/database;
- создать service connection;
- создать YAML pipeline;
- настроить build job;
- добавить publish tasks;
- добавить download artifact;
- добавить deployment/App Service task;
- поставить повторную сборку;
- проверить deployment.

## Ограничение
Azure и Azure DevOps resources намеренно не создавались. Поэтому нельзя безусловно заявлять deployment в Azure.

## GitHub-эквивалент
- YAML pipeline — GitHub Actions `.github/workflows/*.yml`;
- Azure service connection — encrypted GitHub Secrets/OIDC;
- build artifact — `actions/upload-artifact`;
- release/deployment — environment и CD job;
- approvals — environment protections.

## Уже выполнено
- создан CI workflow в YAML;
- выполнен успешный run.

## Необходимо выполнить для полного GitHub-эквивалента
- [x] добавить build artifact;
- [x] добавить отдельный deploy job;
- [x] добавить environment `staging`;
- [x] настроить required reviewer и wait timer;
- [ ] вынести реальные secrets в GitHub Secrets;
- [ ] не хранить credentials в YAML;
- [ ] задокументировать реальный внешний платформу/CD target;
- [x] выполнить run и сохранить logs.

## Безопасный шаблон
```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "Build"
      - uses: actions/upload-artifact@v4
        with:
          name: package
          path: README.md

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment: staging
    steps:
      - uses: actions/download-artifact@v4
        with:
          name: package
      - run: test -f README.md
```

Не публикуйте реальные Azure credentials. Для реального Azure deployment нужен отдельный запрос и разрешение на Azure — оно противоречит текущему ограничению.

Статус: CI YAML, artifact flow и staging approval выполнены; реальный внешний deployment не завершен.

## Подтвержденные артефакты
- CI workflow;
- Pages workflow и GitHub Pages;
- staging environment;
- скриншот Pages: [screenshots/04-pages.png](../screenshots/04-pages.png).
