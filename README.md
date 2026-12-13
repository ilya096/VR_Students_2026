# StudentVR для Unreal Engine 5.7

Набор Blueprint для студенческих проектов на основе **VR Template**. В комплект входят стартовое меню с управлением VR-контроллерами, ходьба стиком, двери и ключи, инструменты и квестовые объекты. Модели, звуки и эффекты для своего проекта можно назначить в редакторе.

**[Проект MyProject для UE 5.7](project/MyProject/)** · **[Blueprint и ГДД StudentVR](project/MyProject/Content/StudentVR/)** · **[Справочник по 111 классам](docs/StudentVR/README.md)**

## Открыть MyProject

1. Клонируйте репозиторий целиком. В папке `project/MyProject` откройте [MyProject.uproject](project/MyProject/MyProject.uproject) в Unreal Engine 5.7. Рядом с файлом проекта должны лежать папки `Config` и `Content`.
2. По умолчанию открывается `VRTemplateMap`. Для проверки меню откройте **Content → StudentVR → StartMenu → L_VRStart** и запустите **VR Preview**. Кнопка «Начать игру» ведёт на `VRTemplateMap`.
3. Все Blueprint, карты и материалы редактируйте в [MyProject](project/MyProject/). Общий набор [StudentVR](project/MyProject/Content/StudentVR/) находится в этом же проекте. Из этой папки переносите готовые объекты в студенческие проекты.

Папки `Saved`, `Intermediate` и `DerivedDataCache` создаёт Unreal Editor. Индивидуальные настройки, включая токен Android File Server, храните в локальном `project/MyProject/Config/UserEngine.ini`. Перед отправкой изменений проверьте, что в `DefaultEngine.ini` не появился `SecurityToken`.

## [Геймдизайн 14 проектов и трёх общих систем](project/MyProject/Content/StudentVR/README.md)

В каждой папке с Blueprint лежит свой `GDD_ИмяПапки.md`. Выберите проект в оглавлении, чтобы узнать, что делает игрок, как связаны объекты, от чего зависит исход и как проверить сцену. Справочник классов поможет найти конкретный компонент или событие графа.

## Графика стартового меню

Для художника подготовлены [памятка по экспорту PNG](project/MyProject/Content/StudentVR/StartMenu/ART_StartMenu.md), [редактируемый макет 800 × 500](docs/StudentVR/StartMenu/WBP_StartMenu_800x500.svg) и [кадр из игры](docs/StudentVR/StartMenu/StartMenu-UE57.png). Можно заменить только фон или нарисовать обе кнопки с тремя состояниями. Подписи остаются в UMG.

## Русский текст

Шрифт для надписей над объектами включён в комплект. Для уже установленных проектов есть [инструкция по обновлению шрифта и поворота стартового меню](project/MyProject/Content/StudentVR/Fonts/README.md). Если команда редактировала `BP_VRObject`, сохраните свой класс и назначьте шрифт вручную.

## Перенести комплект в свой VR Template

1. Закройте Unreal Editor. Скопируйте [папку StudentVR](project/MyProject/Content/StudentVR/) из `project/MyProject/Content` в `Content` своего проекта с VR Template. Итоговый путь к стартовой карте — `Content/StudentVR/StartMenu/L_VRStart.umap`.
2. В **Project Settings → Maps & Modes → Game Default Map** выберите `L_VRStart`. Откройте `WBP_StartMenu` и в **Class Defaults → Gameplay Map** укажите свою игровую карту. [Настройка меню](docs/StudentVR/StartMenu/WBP_StartMenu.md)
3. Для ходьбы правым стиком на игровой карте назначьте `BP_StudentVRGameMode` и добавьте `IMC_SmoothWalk` в **Enhanced Input → Default Mapping Contexts** с приоритетом 1. [Настройка ходьбы и рук](docs/StudentVR/Movement/BP_SmoothVRPawn.md)
4. Откройте `L_VRStart` и запустите **VR Preview**. Наведите контроллер на «Начать игру», нажмите и отпустите курок.

Для первого упражнения поставьте на игровую карту дверь и ключ, присвойте `RequiredKeyID` двери и `KeyID` ключа одинаковое имя. [Дверь](docs/StudentVR/Common/BP_Door.md) · [Ключ](docs/StudentVR/Common/BP_Key.md)
