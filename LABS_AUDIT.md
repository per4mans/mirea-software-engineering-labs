# Аудит соответствия лабораторным

Проверка выполнена для репозитория `per4mans/mirea-software-engineering-labs`.
Ограничение: Azure/Azure DevOps не использовались.

## Фактически проверено

| ЛБ | GitHub-результат | Проверка |
|---|---|---|
| 1 | Репозиторий и Project созданы | репозиторий и Project доступны |
| 2 | Wiki включена, markdown-файлы подготовлены | встроенная Wiki требует первой страницы через веб-интерфейс |
| 3 | CSV/JSON fixtures, validator и Issues подготовлены | validator проходится |
| 4 | Epic, backlog Issues, milestones, Project fields | доступно в Project и Issues |
| 5 | labels, Issue templates, process-аналог | UI views требуют ручной настройки |
| 6 | milestones и roadmap-аналог подготовлен | UI Roadmap требует ручной настройки |
| 7 | hosted CI и workflow-шаблон self-hosted runner | реальный runner требует устройства |
| 8 | CI success/failure/fix прогоны подтверждены | Actions runs доступны |
| 9 | CI YAML, artifact, staging environment и approval | реальный внешний CD требует deployment target |

## Успешные проверки CI/CD
- обычные main-ветка runs завершились success;
- два ранее waiting runs после approval environment завершились success;
- отдельный failure run зафиксирован;
- следующий fix run завершился success.

## Пункты, которые нельзя выполнить буквально
Исходные ЛБ привязаны к Azure DevOps, Microsoft-hosted Azure resources и Azure DevOps UI.
GitHub не предоставляет идентичные сущности:
- Azure organization/project;
- Azure DevOps project wiki repository с `.order`;
- Azure Delivery Plans;
- Azure agent pools;
- Azure service connections;
- Azure App Service/SQL deployment.

Поэтому буквальное выполнение исходных ЛБ в этом ограничении невозможно.
Выполненные GitHub-эквиваленты документированы и не заявлены как Azure.

## Требуется ручное действие в GitHub UI
- создать первую встроенную Wiki-страницу (`Wiki → Create the first page`);
- создать Board и Roadmap views в Project;
- зарегистрировать реальный self-hosted runner на разрешенном устройстве;
- для реального внешнего CD указать target и secrets.
