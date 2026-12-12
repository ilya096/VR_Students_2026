# StudentVR для Unreal Engine 5.7

Набор Blueprint для студенческих проектов на основе **VR Template**. В комплект входят стартовое меню с управлением VR-контроллерами, ходьба стиком, двери и ключи, инструменты и квестовые объекты. Модели, звуки и эффекты для своего проекта можно назначить в редакторе.

**[Скачать готовый комплект](StudentVR_UE5.7.zip)** · **[Открыть справочник по всем 111 классам](docs/StudentVR/README.md)**

## [Геймдизайн 14 проектов и трёх общих систем](Content/StudentVR/README.md)

В каждой папке с Blueprint лежит свой `GDD_ИмяПапки.md`. Выберите проект в оглавлении, чтобы узнать, что делает игрок, как связаны объекты, от чего зависит исход и как проверить сцену. Справочник классов поможет найти конкретный компонент или событие графа.

## Графика стартового меню

[Набор для художника](StudentVR_MenuArt.zip) содержит [памятку по экспорту PNG](Content/StudentVR/StartMenu/ART_StartMenu.md), [редактируемый макет 800 × 500](docs/StudentVR/StartMenu/WBP_StartMenu_800x500.svg) и [кадр из игры](docs/StudentVR/StartMenu/StartMenu-UE57.png). Можно заменить только фон или нарисовать обе кнопки с тремя состояниями. Подписи остаются в UMG.

## Русский текст

Шрифт для надписей над объектами включён в комплект. Для уже установленных проектов есть [обновление шрифта и ориентации стартового меню](StudentVR_UE5.7_FontUpdate.zip). Если команда редактировала `BP_VRObject`, сохраните свой класс и [назначьте шрифт вручную](Content/StudentVR/Fonts/README.md).

## Установка

1. Закройте Unreal Editor. Скопируйте папку `Content/StudentVR` из архива или репозитория в `Content` проекта с VR Template. Итоговый путь к стартовой карте — `Content/StudentVR/StartMenu/L_VRStart.umap`.
2. В **Project Settings → Maps & Modes → Game Default Map** выберите `L_VRStart`. Откройте `WBP_StartMenu` и в **Class Defaults → Gameplay Map** укажите свою игровую карту. [Настройка меню](docs/StudentVR/StartMenu/WBP_StartMenu.md)
3. Для ходьбы правым стиком на игровой карте назначьте `BP_StudentVRGameMode` и добавьте `IMC_SmoothWalk` в **Enhanced Input → Default Mapping Contexts** с приоритетом 1. [Настройка ходьбы и рук](docs/StudentVR/Movement/BP_SmoothVRPawn.md)
4. Откройте `L_VRStart` и запустите **VR Preview**. Наведите контроллер на «Начать игру», нажмите и отпустите курок.

Для первого упражнения поставьте на игровую карту дверь и ключ, присвойте `RequiredKeyID` двери и `KeyID` ключа одинаковое имя. [Дверь](docs/StudentVR/Common/BP_Door.md) · [Ключ](docs/StudentVR/Common/BP_Key.md)
