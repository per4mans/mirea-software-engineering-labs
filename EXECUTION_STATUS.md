# Статус выполнения

Репозиторий и материалы подготовлены строго с ограничением: Azure/Azure DevOps не используются.

## Выполнено фактически
- репозиторий создан;
- GitHub Project создан;
- исходные PDF добавлены;
- markdown-файлы для всех 9 ЛБ подготовлены;
- 9 Issues созданы и добавлены в Project;
- базовый CI workflow создан;
- CI run завершился success;
- тестовые fixtures CSV/JSON и validator добавлены;
- issue templates для task/feature/bug добавлены;
- milestones и Project fields `Priority`, `Area`, `Estimate` созданы;
- Epic и дочерние backlog Issues созданы;
- environment `staging` создан;
- CI workflow публикует artifact и запускает deploy job;
- intentional failure и последующий fix проверены отдельным branch.

## Не выполнено фактически
- приглашение конкретных коллег: нужны GitHub logins или emails;
- первая страница встроенной Wiki должна быть создана через интерфейс GitHub (Wiki включена API);
- Board/Roadmap views не могут быть созданы доступным CLI в этой сессии и требуют интерфейса Projects;
- self-hosted runner требует разрешенного устройства и регистрации runner;
- environment protection/reviewers требует настройки владельца репозитория;
- реальный внешний deployment требует отдельного deployment target и секретов.

Эти пункты не помечены выполненными без подтверждения ссылкой или результатом.
