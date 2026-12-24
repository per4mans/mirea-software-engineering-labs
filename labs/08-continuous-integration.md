# ЛБ 8. Включение непрерывной интеграции со службами Azure

Исходная работа использует Azure DevOps pipeline и пример Parts Unlimited.

## Исходные шаги
- создать project;
- открыть Pipelines;
- создать новый pipeline;
- выбрать репозиторий;
- выбрать template или classic editor;
- настроить agent job;
- добавить tasks build/test;
- поставить pipeline в queue;
- проверить logs и summary;
- изменить код и проверить триггер.

## GitHub-эквивалент
- Pipeline — GitHub Actions workflow;
- agent job — job;
- queued/running pipeline — Actions run;
- build logs — Actions logs;
- pipeline trigger — `push`, `pull_request`.

## Уже выполнено
- создан `.github/workflows/ci.yml`;
- workflow запускается при push/pull_request;
- Actions run завершился `success`.

## Расширить как ТЗ
- [x] отдельные jobs `validate` и `deploy`;
- [x] test-этап с Python validator;
- [x] использовать зависимости `needs`;
- [x] проверить успешный run;
- [x] зафиксировать intentional failing run;
- [x] проверить fix-run success;
- [ ] сохранить ссылки на run и logs.

## Пример структуры
```yaml
name: CI
on:
  push:
  pull_request:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "Build"
  test:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: echo "Test"
```

## Артефакты
- workflow: `.github/workflows/ci.yml`;
- Actions: вкладка репозитория;
- run: https://github.com/per4mans/mirea-software-engineering-labs/actions/runs/51422362128.

Статус: базовая CI выполнена; failing/success scenarios требуют фиксации.

## Подтвержденные артефакты
- `.github/workflows/ci.yml`;
- successful CI runs;
- failure run и subsequent success run;
- скриншот Actions: [screenshots/02-actions.png](../screenshots/02-actions.png).
