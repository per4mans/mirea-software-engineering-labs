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
- environment `staging` защищен required reviewer и 5-minute wait timer;
- CI workflow публикует artifact и запускает deploy job;
- intentional failure и последующий fix проверены отдельным branch.
- markdown Wiki-страницы и `.order` добавлены в репозиторий;
- workflow-шаблон для self-hosted runner с label `lab` добавлен.

## Не выполнено фактически
- первая страница встроенной Wiki должна быть создана через интерфейс GitHub (Wiki включена API);
- Board/Roadmap views не могут быть созданы доступным CLI в этой сессии и требуют интерфейса Projects;
- встроенная Wiki-страница и Wiki git repository требуют создания через интерфейс GitHub;
- self-hosted runner требует разрешенного устройства и регистрации runner: workflow-шаблон готов;
- required reviewer настроен на аккаунт владельца и должен быть подтвержден при запуске environment;
- реальный внешний deployment требует отдельного deployment target и секретов.

Эти пункты не помечены выполненными без подтверждения ссылкой или результатом.
