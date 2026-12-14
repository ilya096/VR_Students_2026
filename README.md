# StudentVR для Unreal Engine 5.7

Набор Blueprint для студенческих проектов на основе **VR Template**. В комплект входят стартовое меню с управлением VR-контроллерами, ходьба стиком, двери и ключи, инструменты и квестовые объекты. Модели, звуки и эффекты для своего проекта можно назначить в редакторе.

**[Проект MyProject для UE 5.7](project/MyProject/)** · **[Blueprint и ГДД StudentVR](project/MyProject/Content/StudentVR/)** · **[Справочник по классам](docs/StudentVR/README.md)**

## [31 тестовая карта и задания для проверки](project/MyProject/Content/StudentVR/TestMaps/README.md)

![Выбор проекта в VR](docs/StudentVR/StartMenu/Projects-UE57.png)

**[Найти ветку своей команды](BRANCHES.md)**

В каталоге 14 прежних проектов на первой странице и 17 новых на второй и третьей. В студенческой ветке «Начать игру» сразу открывает карту команды.

## Быстрая проверка в MyProject

1. Клонируйте репозиторий целиком. В папке `project/MyProject` откройте [MyProject.uproject](project/MyProject/MyProject.uproject) в Unreal Engine 5.7. Рядом с файлом проекта должны лежать папки `Config` и `Content`.
2. При запуске редактора и игры открывается `L_VRStart`. Если редактор восстановил предыдущую карту, откройте **Content → StudentVR → StartMenu → L_VRStart**. Подключите шлем и запустите **Play → VR Preview** с этой карты.
3. Выберите **Все проекты** и нажмите на название проекта курком любой руки. **Далее** и **Назад** листают каталог. **В меню** возвращает на первую страницу. **Начать игру** по-прежнему открывает общую карту `VRTemplateMap`.
4. Отклоните **правый стик** вперёд или вбок. Персонаж идёт относительно направления взгляда, при отпускании останавливается. **Левый стик** поворачивает на 45°. В самом меню ходьба отключена.
5. На тестовой карте развернитесь на 180° от стартового направления. Войдите в бирюзовый круг **В меню** или в оранжевый **Сначала**. Можно менять проекты, оставаясь в VR Preview.

Общая папка для правок и переноса в другие проекты — [MyProject → Content → StudentVR](project/MyProject/Content/StudentVR/). Контекст `IMC_SmoothWalk` уже подключён в `DefaultInput.ini` с приоритетом 1. При смене игровой карты проверьте её **World Settings → GameMode Override**.

## Что хранится в Git

В Git входят `.uproject`, общие настройки из `Config`, карты, Blueprint и остальные исходные ассеты. Кэши UE, временные файлы, архивы и скомпилированные модули остаются локально. Если добавляете плагин, доступный только в бинарном виде, проверьте, как он будет установлен на других ПК. По умолчанию его папка `Binaries` исключена.

Токен Android File Server храните в локальном `project/MyProject/Config/UserEngine.ini`. При первом открытии свежей копии UE может записать `SecurityToken` в отслеживаемый `DefaultEngine.ini`. Перед коммитом перенесите эту строку в `UserEngine.ini` под тем же заголовком секции. Правила `.gitignore` действуют на файлы целиком.

[Пример стенда «Бабушкина теплица»](docs/StudentVR/StartMenu/TestVR_Greenhouse.png) · [Вспомогательные Blueprint](project/MyProject/Content/StudentVR/TestMaps/Kit/README.md)

## [Геймдизайн 31 проекта и трёх общих систем](project/MyProject/Content/StudentVR/README.md)

В каждой папке с Blueprint лежит свой `GDD_ИмяПапки.md`. Выберите проект в оглавлении, чтобы узнать, что делает игрок, как связаны объекты, от чего зависит исход и как проверить сцену. Справочник классов поможет найти конкретный компонент или событие графа.

## Графика стартового меню

Для художника есть [требования к PNG](project/MyProject/Content/StudentVR/StartMenu/ART_StartMenu.md), макеты [главной страницы](docs/StudentVR/StartMenu/WBP_StartMenu_800x500.svg) и [каталога](docs/StudentVR/StartMenu/Projects_800x500.svg), [кадр из игры](docs/StudentVR/StartMenu/StartMenu-UE57.png). Подписи редактируются в UMG.

## Русский текст

Шрифт для надписей над объектами включён в комплект. Для уже установленных проектов есть [инструкция по обновлению шрифта и поворота стартового меню](project/MyProject/Content/StudentVR/Fonts/README.md). Если команда редактировала `BP_VRObject`, сохраните свой класс и назначьте шрифт вручную.

## Перенести комплект в свой VR Template

1. Закройте Unreal Editor. Скопируйте [папку StudentVR](project/MyProject/Content/StudentVR/) из `project/MyProject/Content` в `Content` своего проекта с VR Template. Итоговый путь к стартовой карте — `Content/StudentVR/StartMenu/L_VRStart.umap`.
2. В **Project Settings → Maps & Modes** выберите `L_VRStart` в **Editor Startup Map** и **Game Default Map**. Откройте `WBP_StartMenu` и в **Class Defaults → Gameplay Map** укажите свою игровую карту. [Настройка меню](docs/StudentVR/StartMenu/WBP_StartMenu.md)
3. Для ходьбы правым стиком на игровой карте назначьте `BP_StudentVRGameMode` и добавьте `IMC_SmoothWalk` в **Enhanced Input → Default Mapping Contexts** с приоритетом 1. [Настройка ходьбы и рук](docs/StudentVR/Movement/BP_SmoothVRPawn.md)
4. Откройте `L_VRStart` и запустите **VR Preview**. Наведите контроллер на «Начать игру», нажмите и отпустите курок.

Для первого упражнения поставьте на игровую карту дверь и ключ, присвойте `RequiredKeyID` двери и `KeyID` ключа одинаковое имя. [Дверь](docs/StudentVR/Common/BP_Door.md) · [Ключ](docs/StudentVR/Common/BP_Key.md)
