# ЛБ 5. Планирование в Azure DevOps — часть 2

Исходная работа посвящена настройке process, колонок доски, swimlanes и inherited process.

## Исходные шаги ТЗ
- настроить board columns и split columns;
- создать swimlanes для уровней обслуживания;
- настроить styles/cards;
- создать inherited process `Мой Scrum`;
- создать work item type или поле;
- настроить groups и страницы;
- создать группу `PartsUnlimitedGroup`;
- назначить process/project.

## GitHub-эквивалент
- Board — Project view;
- swimlanes — custom fields или filters;
- split columns — не идентичны Azure и не всегда доступны как один механизм;
- inherited process — labels/templates/configuration в репозитории;
- work item custom fields — Project fields;
- process permissions — repository/project permissions.

## Выполнить в GitHub
- [ ] создать Project views `Board`, `Table`, `Roadmap`;
- [ ] создать custom fields `Priority`, `Area`, `Estimate`;
- [ ] создать labels `epic`, `feature`, `bug`, `task`;
- [ ] создать Issue templates;
- [ ] создать board columns с использованием Status;
- [ ] настроить filters для Critical/Normal/Low;
- [ ] задокументировать правила workflow.

## Issue templates
Добавьте `.github/ISSUE_TEMPLATE/bug.yml`, `feature.yml`, `task.yml`, если требуется преподавателем.

## Чек-лист контроля
- [ ] Board отображает Status.
- [ ] Table содержит assignee и due date.
- [ ] Roadmap содержит milestones.
- [ ] В репозитории есть templates.
- [ ] Отличия от Azure process задокументированы.

Статус: структура Project создана; детальная конфигурация требует действий через интерфейс.
