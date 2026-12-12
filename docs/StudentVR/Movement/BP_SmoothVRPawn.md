# VR-персонаж с ходьбой стиком · `BP_SmoothVRPawn`

[К справочнику](../README.md) · Ходьба и руки в VR

Используйте через [BP_StudentVRGameMode](BP_StudentVRGameMode.md). Правый стик перемещает относительно горизонтального направления взгляда, левый поворачивает. `WalkSpeed` задаёт скорость в см/с. Выключение `SmoothWalking` возвращает телепорт. `UseNavMesh` ограничивает шаг навигационной сеткой. Курок удерживающей руки использует предмет, свободной — ищет ближайшую интерактивную точку в пределах `UseDistance`.

## Как оформить

Камера, руки и контроллеры взяты из установленного VR Template. Для оформления уровня обычно достаточно редактировать дочерние объекты.

## Структура

**Родитель** — `Pawn`. Ассет в Content Browser — `Content/StudentVR/Movement/BP_SmoothVRPawn`.

| Компонент | Тип | К чему прикреплён |
| --- | --- | --- |
| `Camera` | CameraComponent | `VROrigin` |
| `MotionControllerLeftGrip` | MotionControllerComponent | `VROrigin` |
| `MotionControllerRightGrip` | MotionControllerComponent | `VROrigin` |
| `TeleportTraceNiagaraSystem` | NiagaraComponent | `VROrigin` |
| `WidgetInteractionLeft` | WidgetInteractionComponent | `MotionControllerLeftAim` |
| `WidgetInteractionRight` | WidgetInteractionComponent | `MotionControllerRightAim` |
| `MotionControllerLeftAim` | MotionControllerComponent | `VROrigin` |
| `MotionControllerRightAim` | MotionControllerComponent | `VROrigin` |
| `HeadMountedDisplayMesh` | StaticMeshComponent | `Camera` |
| `HandLeft` | BP_MannequinsXR | `MotionControllerLeftGrip` |
| `HandRight` | BP_MannequinsXR | `MotionControllerRightGrip` |
| `XRDeviceVisualizationLeft` | XRDeviceVisualizationComponent | `MotionControllerLeftGrip` |
| `XRDeviceVisualizationRight` | XRDeviceVisualizationComponent | `MotionControllerRightGrip` |
| `VROrigin` | SceneComponent | корень |
| `VRNotifications` | VRNotificationsComponent | корень |

## Параметры

| Поле этого класса | Тип | Начальное значение | Назначение |
| --- | --- | --- | --- |
| `ProjectedTeleportLocation` | Vector | (X=0,Y=0,Z=0) | Рассчитанная точка штатного телепорта. |
| `bValidTeleportLocation` | Boolean | выкл. | У штатного телепорта найдена допустимая цель. |
| `bTeleportTraceActive` | Boolean | выкл. | Идёт поиск точки телепорта. |
| `GrabRadiusFromGripPosition` | Float | 6 | Радиус поиска захватываемого объекта вокруг ладони, в сантиметрах. |
| `TeleportVisualizerReference` | BP_TeleportVisualizer | не задано | Созданный указатель цели телепорта. |
| `SnapTurnDegrees` | Float | -45 | Шаг дискретного поворота в градусах. |
| `TeleportTracePathPositions` | массив · Vector | пустой список | Рассчитанные точки дуги телепорта. |
| `TeleportProjectPointToNavigationQueryExtent` | Vector | (X=0,Y=0,Z=0) | Область поиска точки на навигационной сетке для телепорта. |
| `HeldComponentLeft` | BP_GrabComponent | не задано | Компонент захвата предмета левой руки. |
| `HeldComponentRight` | BP_GrabComponent | не задано | Компонент захвата предмета правой руки. |
| `MenuReference` | BP_Menu | не задано | Экземпляр меню VR Template. |
| `UseNavMesh` | Boolean | выкл. | Включите, чтобы ограничить ходьбу построенным NavMesh. По умолчанию используются коллизии пола и стен. |
| `SmoothWalking` | Boolean | вкл. | Ходьба вместо телепорта на правом стике. |
| `WalkSpeed` | Float | 160 | Скорость в см/с |
| `UseDistance` | Float | 28 | Максимальное расстояние от руки до стационарного объекта, в см. |
| `ClosestStation` | BP_Station | не задано | Точка взаимодействия, выбранная поиском свободной руки. |
| `NearestDistance` | Float | 28 | Расстояние до найденной точки в сантиметрах. |
| `TriggerDownLeft` | Boolean | выкл. | Состояние курка левой руки. |
| `TriggerDownRight` | Boolean | выкл. | Состояние курка правой руки. |

## Что происходит в Event Graph

| Событие | Действие |
| --- | --- |
| `ReceiveBeginPlay` | Инициализирует VR-персонажа и штатные системы шаблона. |
| `IA_Grab_Left_Pressed` | Ищет предмет для захвата левой рукой. |
| `IA_Move` | Обрабатывает штатный ввод телепорта с учётом режима SmoothWalking. |
| `IA_Turn` | Поворачивает игрока на шаг SnapTurnDegrees. |
| `IA_Grab_Right_Pressed` | Ищет предмет для захвата правой рукой. |
| `IA_Menu_Toggle_Left` | Обрабатывает вызов меню с левой руки. |
| `IA_Menu_Toggle_Right` | Обрабатывает вызов меню с правой руки. |
| `IA_Hand_ThumbUp_Right` | Передаёт ввод для позы правой руки в анимацию VR Template. |
| `IA_Hand_Point_Right` | Передаёт ввод для позы правой руки в анимацию VR Template. |
| `IA_Hand_Point_Left` | Передаёт ввод для позы левой руки в анимацию VR Template. |
| `IA_Hand_ThumbUp_Left` | Передаёт ввод для позы левой руки в анимацию VR Template. |
| `IA_Hand_IndexCurl_Left` | Передаёт ввод для позы левой руки в анимацию VR Template. |
| `IA_Hand_IndexCurl_Right` | Передаёт ввод для позы правой руки в анимацию VR Template. |
| `IA_Hand_Grasp_Left` | Передаёт ввод для позы левой руки в анимацию VR Template. |
| `IA_Hand_Grasp_Right` | Передаёт ввод для позы правой руки в анимацию VR Template. |
| `HideUnhideHand` | Меняет видимость модели руки при взаимодействии. |
| `IA_Grab_Left_Released` | Отпускает предмет из левой руки. |
| `IA_Grab_Right_Released` | Отпускает предмет из правой руки. |
| `WalkStick` | Из осей правого стика и горизонтального направления камеры вычисляет следующий шаг. |
| `CommitStep` | Проверяет препятствие капсулой перед перемещением персонажа. |
| `UseLeft` | Использует предмет в левой руке либо ближайшую доступную точку UsePoint. |
| `UseRight` | Использует предмет в правой руке либо ближайшую доступную точку UsePoint. |
| `IA_SmoothWalk` | Передаёт двумерное значение стика в WalkStick. |

Функции шаблона в **My Blueprint** — `StartTeleportTrace`, `TeleportTrace`, `IsValidTeleportLocation`, `EndTeleportTrace`, `TryTeleport`, `GetGrabComponentNearMotionController`, `SnapTurn`, `ToggleMenu`.

### Контекст ввода для правого стика

В **Project Settings → Engine → Enhanced Input → Default Mapping Contexts** добавьте строку с `IMC_SmoothWalk`, приоритетом **1** и включённым **Add Immediately**. Сохраните штатные контексты VR Template и перезапустите редактор перед запуском VR Preview.

| Ассет в Movement | Роль |
| --- | --- |
| `IA_SmoothWalk` | Действие Axis2D. X задаёт боковое смещение, Y — движение вперёд и назад. Радиальная мёртвая зона 0,16 отсекает дрейф около центра. |
| `IMC_SmoothWalk` | Сопоставляет пары осей X/Y правого контроллера с одним действием. Есть привязки для Oculus Touch, Valve Index, Mixed Reality, правого трекпада Vive и правого стика геймпада. |

Если руки работают, а ходьба отсутствует, проверьте **GameMode Override** на этой карте, **SmoothWalking**, наличие контекста и оси вашего профиля контроллера в `IMC_SmoothWalk`. При `UseNavMesh` поверхность должна попадать в построенную навигационную сетку.

## Проверка в VR

Пройдите прямо, боком и по диагонали. Проверьте стену и край площадки. Возьмите фонарик одной рукой, а другой нажмите выключатель.
