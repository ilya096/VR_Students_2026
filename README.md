# Тени отеля «Беркли» · VR для Unreal Engine 5.7

Ветка `codex/student/BerkeleyHotel` содержит проект команды, стартовое меню и тестовую карту `TestVR_BerkeleyHotel`.

[ГДД](project/MyProject/Content/StudentVR/BerkeleyHotel/GDD_BerkeleyHotel.md) · [Задание для проверки](project/MyProject/Content/StudentVR/TestMaps/README.md) · [Справочник по Blueprint](docs/StudentVR/README.md) · [Оформление меню](project/MyProject/Content/StudentVR/StartMenu/ART_StartMenu.md)

## Запуск

1. Откройте [MyProject.uproject](project/MyProject/MyProject.uproject) вместе с папками `Content` и `Config`. Если редактор восстановил другой уровень, откройте **Content → StudentVR → StartMenu → L_VRStart**.
2. Запустите **VR Preview**. Наведите луч любого контроллера на **Начать игру** и отпустите курок над кнопкой. Загрузится карта «Тени отеля «Беркли»».
3. Правый стик отвечает за ходьбу относительно взгляда, левый поворачивает на 45°. В меню ходьба отключена.
4. За стартовой точкой находятся круги **Сначала** и **В меню**. Чтобы завершить сеанс, вернитесь в меню и нажмите **Выйти из игры**.

## Работа над уровнем

[Папка StudentVR](project/MyProject/Content/StudentVR/README.md) содержит механику проекта и её зависимости. Для нового прохода возьмите `BP_Door` и `BP_Key` из `Common`. [Как настроить замок](project/MyProject/Content/StudentVR/Common/GDD_Common.md)

Чтобы запускать собственную карту, выберите её в **WBP_StartMenu → Class Defaults → Gameplay Map**. На уровне установите **World Settings → GameMode Override → BP_StudentVRGameMode** и разместите **Player Start**. Сохраните изменения.

Перед сменой ветки сохраните работу и закройте Unreal Editor. Другие команды работают в собственных ветках. Общие правки переносите выборочно, чтобы сохранить меню и состав проекта.
