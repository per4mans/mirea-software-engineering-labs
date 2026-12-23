# О проекте

## Название

**Mirea Software Engineering Labs** — учебный репозиторий GitHub-эквивалента лабораторных работ по программной инженерии.

## Назначение

Проект демонстрирует планирование, хранение документации, тестовые данные и автоматизацию сборки без Azure и Azure DevOps. Исходные ЛБ рассчитаны на Azure DevOps, поэтому элементы их интерфейсов сопоставлены с доступными возможностями GitHub.

| Область | Azure DevOps в исходной ЛБ | GitHub-эквивалент |
|---|---|---|
| Организация и проект | Organization/Project | аккаунт/репозиторий/Project |
| Работа с задачами | Boards и work items | Issues, Labels, Milestones, Projects |
| Документация | Project Wiki | GitHub Wiki и markdown |
| Исходный код | Repos | Git repository |
| Сборка | Pipelines и agents | Actions и runners |
| Поставка | Delivery Plans и Releases | Milestones, Roadmap, environments |

## Основные артефакты

- [`labs/`](https://github.com/per4mans/mirea-software-engineering-labs/tree/main/labs) — тексты и статусы по девяти лабораторным;
- [`source-pdfs/`](https://github.com/per4mans/mirea-software-engineering-labs/tree/main/source-pdfs) — исходные методички;
- [`data/`](https://github.com/per4mans/mirea-software-engineering-labs/tree/main/data) — тестовые данные и проверка;
- [`.github/workflows/`](https://github.com/per4mans/mirea-software-engineering-labs/tree/main/.github/workflows) — CI и workflow для runner;
- [`wiki/`](https://github.com/per4mans/mirea-software-engineering-labs/tree/main/wiki) — исходные markdown-страницы документации.

## Планирование

В GitHub Project `Программная инженерия — лабораторные` добавлены девять лабораторных Issues и отдельный Epic с дочерними Feature/Task Issues. В Project доступны стандартные поля и пользовательские поля `Priority`, `Area`, `Estimate`.

- [GitHub Project](https://github.com/users/per4mans/projects/1)
- [Issues](https://github.com/per4mans/mirea-software-engineering-labs/issues)
- [Milestones](https://github.com/per4mans/mirea-software-engineering-labs/milestones)

## CI/CD

Основной workflow [ci.yml](https://github.com/per4mans/mirea-software-engineering-labs/blob/main/.github/workflows/ci.yml) проверяет структуру репозитория и тестовые данные, создает package artifact и запускает job в environment `staging`. Для environment настроены required reviewer и wait timer.

Реальный внешний deployment не заявлен: отсутствует конкретная целевая платформа и deployment-секреты. Реальный self-hosted runner также не зарегистрирован до получения разрешенного устройства.

## Навигация

- [Главная](Home)
- [События февраля](События-Февраля)
- [Предстоящие события](Предстоящие-события)
