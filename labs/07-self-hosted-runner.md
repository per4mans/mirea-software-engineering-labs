# ЛБ 7. Настройка обработчика сборочной линии

Исходная работа описывает Azure Pipelines agent, capabilities и agent pool.

## Исходные понятия
- pipeline запускает jobs;
- agent выполняет jobs;
- Microsoft-hosted и self-hosted агенты;
- pool и capabilities;
- PAT для регистрации агента;
- interactive и service режимы;
- только один job за раз для некоторых режимов.

## Исходные шаги
1. Создать проект.
2. Создать PAT с правами Agent Pools.
3. Скачать agent на сервер.
4. Распаковать и выполнить `config.cmd`/`config.sh`.
5. Ввести URL организации и PAT.
6. Выбрать pool/name/work.
7. Запустить interactive или service.
8. Проверить agent в pool.
9. Использовать pool в pipeline.

## GitHub-эквивалент
- hosted agent — GitHub-hosted runner;
- self-hosted agent — GitHub Actions self-hosted runner;
- agent pool — runner groups (платный/Enterprise функционал может отличаться);
- capabilities — labels;
- PAT — runner registration token из GitHub Settings.

## Безопасность
Не публиковать runner token/PAT. Не запускать недоверенные workflows на самодельном runner, который имеет доступ к секретам. Самостоятельный runner на общем устройстве не рекомендуется.

## Что сделать в GitHub
- [x] проверить hosted workflow на `ubuntu-latest`;
- [x] подготовить workflow-шаблон для self-hosted runner;
- [ ] при наличии разрешенного устройства настроить self-hosted runner;
- [ ] присвоить и подтвердить labels;
- [ ] выполнить тестовый job на реальном runner;
- [ ] удалить/отключить runner после лабораторной;

## Проверка
Проверьте вкладку `Settings → Actions → Runners` и журнал workflow.

Статус: hosted runner CI используется и workflow-шаблон готов; реальный self-hosted runner не настроен без разрешенного устройства.

## Подтвержденные артефакты
- hosted CI;
- runner `MacBook-Air-amort`, status online;
- label `lab`;
- успешный run self-hosted runner workflow.
