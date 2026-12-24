# Бабушкина теплица · GreenhousePlus

Однопользовательский VR-квест на Unreal Engine 5.7. Прочитайте бабушкину записку, откройте раздвижную дверь, ухаживайте за растением и найдите скрытое послание с помощью очков.

**Запуск актуальной игры** — откройте [babushkina_teplitsa.uproject](project/Babushkina_teplitsa/babushkina_teplitsa.uproject) и карту `/Game/VRTemplate/VRTemplateMap`. Для новой копии сначала [загрузите пакеты Git LFS](project/Babushkina_teplitsa/README.md#запуск-в-windows).

| Действие | Управление |
| --- | --- |
| Ходьба и поворот | Правый стик для движения относительно взгляда, левый для поворота на 45° |
| Предметы | Удерживайте Grip, применяйте курком той же руки |
| Дверь | Возьмитесь за ручку и сдвиньте створку вдоль стены. Отпустите Grip, чтобы оставить её в выбранном положении |

[Механики и прохождение](project/Babushkina_teplitsa/README.md) · [Классы сцены](project/Babushkina_teplitsa/SCENE.md) · [Приёмка в VR](project/Babushkina_teplitsa/TESTING.md) · [Результаты проверок](project/Babushkina_teplitsa/HANDOFF.md) · [Репозиторий команды](https://github.com/villow-rgb/Babushkina_teplitsa)

---

## Исходный учебный проект MyProject

Следующие инструкции относятся только к учебному стенду. У самостоятельной версии GreenhousePlus другой порядок запуска.

Ветка `codex/student/Greenhouse` содержит проект команды, стартовое меню и тестовую карту `TestVR_Greenhouse`.

[ГДД](project/MyProject/Content/StudentVR/Greenhouse/GDD_Greenhouse.md) · [Задание для проверки](project/MyProject/Content/StudentVR/TestMaps/README.md) · [Справочник по Blueprint](docs/StudentVR/README.md) · [Оформление меню](project/MyProject/Content/StudentVR/StartMenu/ART_StartMenu.md)

### Запуск учебного стенда

1. Откройте [MyProject.uproject](project/MyProject/MyProject.uproject) вместе с папками `Content` и `Config`. Если редактор восстановил другой уровень, откройте **Content → StudentVR → StartMenu → L_VRStart**.
2. Запустите **VR Preview**. Наведите луч любого контроллера на **Начать игру** и отпустите курок над кнопкой. Загрузится карта «Бабушкина теплица».
3. Правый стик отвечает за ходьбу относительно взгляда, левый поворачивает на 45°. В меню ходьба отключена.
4. За стартовой точкой находятся круги **Сначала** и **В меню**. Чтобы завершить сеанс, вернитесь в меню и нажмите **Выйти из игры**.

### Работа над учебным уровнем

[Папка StudentVR](project/MyProject/Content/StudentVR/README.md) содержит механику проекта и её зависимости. Для нового прохода возьмите `BP_Door` и `BP_Key` из `Common`. [Как настроить замок](project/MyProject/Content/StudentVR/Common/GDD_Common.md)

Чтобы запускать собственную карту, выберите её в **WBP_StartMenu → Class Defaults → Gameplay Map**. На уровне установите **World Settings → GameMode Override → BP_StudentVRGameMode** и разместите **Player Start**. Сохраните изменения.

Перед сменой ветки сохраните работу и закройте Unreal Editor. Другие команды работают в собственных ветках. Общие правки переносите выборочно, чтобы сохранить меню и состав проекта.
