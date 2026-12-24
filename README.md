# Лабораторные работы по программной инженерии

GitHub-эквивалент прикрепленных лабораторных по Azure DevOps. Все практики выполняются в GitHub; Azure и Azure DevOps не используются.

## Структура

- `labs/` — задания и отчеты по лабораторным.
- `wiki/` — материалы в формате GitHub Wiki.
- `data/` — тестовые данные.
- `.github/workflows/` — примеры GitHub Actions.

## Соответствие Azure DevOps и GitHub

| Azure DevOps | GitHub |
|---|---|
| Organization/Project | Organization/Repository/Project |
| Wiki | GitHub Wiki или markdown в `wiki/` |
| Repos | Repositories |
| Boards/Backlog/Sprints | Issues, Milestones, Projects |
| Test Plans | Issues/labels и тестовые наборы |
| Pipelines | GitHub Actions |
| Azure Repos agent | Hosted/self-hosted runner |

## Лабораторные

1. [Организация и проект](labs/01-azure-devops-github.md)
2. [Wiki](labs/02-wiki.md)
3. [Подготовка тестовых данных](labs/03-test-data.md)
4. [Планирование 1](labs/04-planning-1.md)
5. [Планирование 2](labs/05-planning-2.md)
6. [Календарь и поставки](labs/06-calendar-delivery.md)
7. [Обработчик сборочной линии](labs/07-self-hosted-runner.md)
8. [Непрерывная интеграция](labs/08-continuous-integration.md)
9. [CI/CD YAML](labs/09-cicd-yaml.md)

## Скриншоты

Реальные публичные страницы репозитория зафиксированы в папке [screenshots/](screenshots/):

- [репозиторий](screenshots/01-repository.png);
- [Actions](screenshots/02-actions.png);
- [Wiki](screenshots/03-wiki.png);
- [GitHub Pages](screenshots/04-pages.png).

Project не добавлен в виде скриншота: в браузере Safari без входа в аккаунт открывался 404 страницы проектов. Фактические views проверены через GitHub API.
