# ЛБ 4. Планирование в Azure DevOps — часть 1

Исходная лабораторная охватывает создание проекта из шаблона, команд, Epic, backlog, sprint и доски.

## Исходные шаги
- создать проект и выбрать process template Agile;
- создать команду `PUL-Web`;
- открыть Work Items и создать Epic;
- заполнить title/description Epic;
- создать backlog items;
- назначить area/team;
- открыть board и перемещать карточки по колонкам;
- настроить sprint dates и capacity;
- создать work items для sprint;
- назначить work items на итерацию;
- проверить dashboard и taskboard.

## GitHub-эквивалент
| Azure DevOps | GitHub |
|---|---|
| Team | Repository collaborators/team |
| Epic | Issue/label `epic` или parent issue |
| Product backlog | Issues с labels и Project |
| Sprint | Milestone или iteration-like views |
| Board | Project Board |
| Capacity | assignees/Milestone (ручной аналог) |

## Выполненная подготовка
- GitHub Project создан;
- 9 лабораторных Issues созданы и добавлены в Project.
- Создан Epic Issue модернизации Parts Unlimited и дочерние Issues.
- Созданы Milestones и fields `Priority`, `Area`, `Estimate`.

## Нужно заполнить
- [x] создать Epic Issue с описанием Parts Unlimited;
- [x] создать дочерние Issues;
- [x] назначить/создать labels `epic`, `feature`, `bug`, `task`;
- [x] создать Milestones-аналоги этапов;
- [ ] назначить assignees конкретным пользователям;
- [ ] заполнить значения `Priority`, `Area`, `Estimate`;
- [ ] создать и подтвердить Board view;
- [ ] назначить due date конкретным Issues;
- [ ] перемещать Issues по Status.

## Предлагаемая структура
1. Epic: модернизация Parts Unlimited Web.
2. Feature: каталог товаров.
3. Feature: корзина.
4. Feature: checkout.
5. Task: тестовые данные.
6. Task: CI.

Статус: каркас backlog и планирования создан; заполнение Project values, assignees и UI views требует ручной проверки.

## Подтвержденные артефакты
- Project с laboratory и backlog items;
- Issues, Epic и дочерние задачи;
- assignees и Priority/Area/Estimate.
